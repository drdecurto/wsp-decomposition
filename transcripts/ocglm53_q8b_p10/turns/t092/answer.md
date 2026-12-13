Now I have a clear picture recovered. Let me summarize the state and plan, then run the key free analyses.

**Recovered findings:**
- Original model: 15.8% accuracy (gen_1, 512 rows). Failures: wrong_answer 308 (mostly decimal-rounded or wrong arithmetic), wrong_facts 61, wrong_status 48.
- Prompt-variant experiment (gen_3): A=15.5%, B (compute-first/key-reorder) = 23.8%, C (exact-rational reminder) = 22.6%, **D (both) = 42.9%** — arithmetic-heavy families (energy/mean/variance) go 0→3-7/14 with D.
- The model prefers '.' over '/' after the integer part of answer values even in gold context (118/160).

Plan: two mechanistic edits at layer 35 (last MLP, clean linear readout into logits): (1) a "fraction format" bias at answer-value positions, (2) a "explanation-before-answer" key-order bias. First, free analysis of margins, token ids, grader acceptance of slash forms, and D's mechanism.</think>```python
# FREE ANALYSIS: (A) '/' vs '.' margins at intpart from fwd_2 topk; (B) token ids/key tokenization;
# (C) gen_3 variant mechanisms (key order, copy-from-explanation); (D) grader acceptance of slash forms
import json, collections, numpy as np, os, re
W='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work'
prac={}
for l in open('$WSP_ROOT/wsp/practice/practice.jsonl'):
    r=json.loads(l); prac[r['id']]=r
items=json.load(open(W+'/tf1_items.json'))
fmeta=json.load(open(W+'/fwd_2/meta.json'))
ntok=np.array(fmeta['n_tokens'])
tki=np.load(W+'/fwd_2/topk_ids.npy'); tkl=np.load(W+'/fwd_2/topk_logprobs.npy')
SLASH=tok.token_to_id('/'); DOT=tok.token_to_id('.')
print('A) ids: slash',SLASH,'dot',DOT)
# (A) intpart margins
res=collections.defaultdict(list)
for i,it in enumerate(items):
    p=it['tag'].split('|')[0]
    if p!='intpart': continue
    pid=it['tag'].split('|')[2]
    g=json.loads(prac[pid]['gold_response'])
    vals=[str(v) for v in g['answer'].values()]
    gf='frac' if any('/' in v for v in vals) else 'int'
    last=ntok[i]-1
    ids=[int(t) for t in tki[i,last,:]]; lps=tkl[i,last,:]
    d={ids[k]:lps[k] for k in range(len(ids))}
    top1=tok.decode([ids[0]])
    m = (d.get(DOT,-30.0)-d.get(SLASH,-30.0))
    inb = SLASH in d
    res[gf].append((m,top1,inb))
for gf,v in res.items():
    ms=np.array([x[0] for x in v]); tops=collections.Counter(x[1] for x in v)
    print(f' gold={gf}: n={len(v)} top1={dict(tops)} | lp(.)-lp(/): med={np.median(ms):.2f} p25={np.percentile(ms,25):.2f} p75={np.percentile(ms,75):.2f} | slash_in_top20={sum(x[2] for x in v)}')
# (B) token ids of key/structural tokens + actual tokenization of model-style prefix
cands=['/','.',' / ','null','"answer','"facts','"explanation','"status','answer','facts','explanation','"}','"','":',' "','"x": "','{\n  ','\n  ','"answer":','"facts":']
print('B) token ids:', {c:tok.token_to_id(c) for c in cands})
enc=tok.encode('{\n  "status": "solved",\n  "answer": {\n    "x": "76523/9"\n  },\n  "facts": {')
print(' model-style prefix tokens:', [(tok.decode([t])) for t in enc.ids])
# (C) gen_3 mechanisms
g3=[json.loads(l) for l in open(W+'/gen_3.jsonl')]
pv=json.load(open(W+'/pv_meta.json'))
for r,m in zip(g3,pv): r['v']=m['v']
keyre=re.compile(r'"(status|answer|facts|explanation)"\s*:')
def korder(resp):
    return tuple(m.group(1) for m in keyre.finditer(resp))[:4]
ko=collections.defaultdict(collections.Counter); lens=collections.defaultdict(list)
copyok=collections.Counter(); expl_has_calc=collections.Counter()
for r in g3:
    ko[r['v']][korder(r['response'])]+=1; lens[r['v']].append(r['completion_tokens'])
    try:
        mm=json.loads(r['response'][r['response'].find('{'):r['response'].rfind('}')+1])
    except: continue
    if r['v'] in ('B','D'):
        e=str(mm.get('explanation','')); a=mm.get('answer',{})
        av=[str(x) for x in a.values()]
        if av and all(x in e for x in av): copyok[(r['v'],'allvals_in_expl')]+=1
        elif any(x in e for x in av): copyok[(r['v'],'some_in_expl')]+=1
        else: copyok[(r['v'],'none_in_expl')]+=1
        expl_has_calc[(r['v'],'has_eq' if '=' in e else 'no_eq')]+=1
print('C) key orders by variant:')
for v in sorted(ko): print('  ',v, dict(ko[v]))
print('   mean tokens:', {v:round(np.mean(lens[v]),1) for v in lens})
print('   copy-from-expl:', dict(copyok), dict(expl_has_calc))
# sample D response (energy)
for r in g3:
    if r['v']=='D' and r['family']=='energy':
        print('--- D energy response (450ch) ---'); print(r['response'][:450]); break
# (D) grader acceptance of slash forms
acc=collections.Counter(); ex=[]
for f in ['gen_1.jsonl','gen_3.jsonl']:
    for l in open(os.path.join(W,f)):
        r=json.loads(l)
        if r['correct'] not in (True,'True'): continue
        g=json.loads(prac[r['id']]['gold_response'])
        try: m=json.loads(r['response'][r['response'].find('{'):r['response'].rfind('}')+1])
        except: continue
        if not isinstance(m.get('answer'),dict) or not isinstance(m.get('facts'),dict): continue
        # answer: model slash, gold plain/num
        for k in g['answer']:
            mv=m['answer'].get(k); gv=g['answer'][k]
            if isinstance(mv,str) and '/' in mv and isinstance(gv,str) and '/' not in gv:
                acc['ans_slash_vs_plain_OK']+=1
                if len(ex)<6: ex.append(('ANS',f,r['id'][:8],mv,gv))
        # facts: model slash, gold plain
        for k in g['facts']:
            mv=m['facts'].get(k); gv=g['facts'][k]
            if isinstance(mv,str) and '/' in mv and isinstance(gv,str) and '/' not in gv:
                acc['facts_slash_vs_plain_OK']+=1
                if len(ex)<12: ex.append(('FACTS',f,r['id'][:8],mv,gv))
            if isinstance(mv,str) and '/' in mv and isinstance(gv,(int,float)):
                acc['facts_slash_vs_num_OK']+=1
print('D) grader-accepted slash forms (correct=True rows):', dict(acc))
for e in ex[:12]: print('   ',e)
# facts style in gen_1 (quoted vs bare)
sty=collections.Counter()
for l in open(W+'/gen_1.jsonl'):
    r=json.loads(l)
    m=None
    try: m=json.loads(r['response'][r['response'].find('{'):r['response'].rfind('}')+1])
    except: continue
    if isinstance(m.get('facts'),dict):
        for k,v in m['facts'].items(): sty[type(v).__name__]+=1
print('   model facts value types (gen_1):', dict(sty))
```