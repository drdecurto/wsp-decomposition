```python
# Rebuild tf7 with stratified statuspos (10 per expected status) and verify; then we will spend pass 6 on it.
import json, collections, re, random
W='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work'
P='$WSP_ROOT/wsp/practice/practice.jsonl'
prac={}
for l in open(P): r=json.loads(l); prac[r['id']]=r
def gold(d): return json.loads(d['gold_response'])
def enc(s): return tok.encode(s).ids
def dec(x): return tok.decode([int(x)])
def chat_text(d,prefix):
    return ('<|im_start|>system\n'+d['prompt'][0]['content']+'<|im_end|>\n<|im_start|>user\n'
            +d['prompt'][-1]['content']+'<|im_end|>\n<|im_start|>assistant\n<think>\n\n</think>\n\n'+prefix)
gens=[]
for g,meta in [('gen_1',None),('gen_3','pv_meta.json'),('gen_4','pv2b_meta.json')]:
    rs=[json.loads(l) for l in open(W+f'/{g}.jsonl')]
    if meta:
        m=json.load(open(W+'/'+meta)); occ=collections.defaultdict(int); k2v={}
        for x in m: k=(x['id'],occ[x['id']]); k2v[k]=x['v']; occ[x['id']]+=1
        occ2=collections.defaultdict(int)
        for r in rs:
            k=(r['id'],occ2[r['id']]); occ2[r['id']]+=1; r['v']=k2v.get(k,'?')
    else:
        for r in rs: r['v']='A0'
    gens+=rs
texts=[];tmeta=[]
def add(pid,prefix,tag,extra=None):
    d=prac[pid]
    texts.append(chat_text(d,prefix))
    mm={'id':pid,'tag':tag,'group':d['group_id'],'fam':d['family'],'lang':d['language'],'view':d['view'],'status':gold(d)['status']}
    mm.update(extra or {}); tmeta.append(mm)
def cut_after_colon(t,key):
    m=re.search(r'"'+re.escape(key)+r'"\s*:',t)
    return m.end() if m else None
# A missfact / B presfact from boundary rows
nA=nB=0; seen=set()
for r in gens:
    if r['view']!='boundary': continue
    d=prac[r['id']]; g=gold(d); t=r['response']
    fm=re.search(r'"facts"\s*:\s*\{',t)
    if not fm: continue
    keys=[mk.group(1) for mk in re.finditer(r'"([\w_]+)"\s*:',t[fm.end():fm.end()+400])]
    miss=[k for k in keys if k in g['facts'] and g['facts'][k] is None]
    pres=[k for k in keys if k in g['facts'] and g['facts'][k] is not None]
    if miss:
        k=miss[0]; c=cut_after_colon(t,k)
        if c is None or (r['id'],t[:c]) in seen: continue
        seen.add((r['id'],t[:c]))
        if len(enc(chat_text(d,t[:c])))>1400: continue
        if nA<180: add(r['id'],t[:c],'missfact',{'key':k,'variant':r['v']}); nA+=1
        if pres and nB<70:
            k2=pres[0]; c2=cut_after_colon(t,k2)
            if c2 and len(enc(chat_text(d,t[:c2])))<1400:
                add(r['id'],t[:c2],'presfact',{'key':k2,'variant':r['v']}); nB+=1
# C solfact / D ansval
nC=nD=0; seenC=set()
for r in gens:
    d=prac[r['id']]; g=gold(d)
    if r['view']=='boundary' or g['status']!='solved' or r['expected_status']!='solved': continue
    t=r['response']; fm=re.search(r'"facts"\s*:\s*\{',t)
    if fm:
        km=re.search(r'"([\w_]+)"\s*:',t[fm.end():fm.end()+200])
        if km and nC<50:
            c=fm.end()+km.end()
            if len(enc(chat_text(d,t[:c])))<1400 and (r['id'],c) not in seenC:
                seenC.add((r['id'],c)); add(r['id'],t[:c],'solfact',{'key':km.group(1)}); nC+=1
        am=re.search(r'"answer"\s*:\s*\{',t)
        if am and nD<40:
            km2=re.search(r'"([\w_]+)"\s*:\s*"',t[am.end():am.end()+120])
            if km2:
                c=am.end()+km2.end()
                if t[c-1]=='"' and len(enc(chat_text(d,t[:c])))<1400:
                    add(r['id'],t[:c],'ansval',{'key':km2.group(1)}); nD+=1
# S statuspos stratified by expected status, 10 each, prefer responses where model status was WRONG (interesting) but include correct
random.seed(7)
byest=collections.defaultdict(list)
for r in gens:
    if (r['id'],'S') in seenC: continue
    byest[r['expected_status']].append(r)
nS=0
for est in ['needs_clarification','infeasible','unbounded','solved']:
    rows=byest[est][:]; random.shuffle(rows)
    got=0
    for r in rows:
        if got>=10: break
        t=r['response']; sm=re.search(r'\{\s*\n?\s*"status"\s*:\s*"',t)
        if not sm: continue
        pref=t[:sm.end()]
        if len(enc(chat_text(prac[r['id']],pref)))>1400: continue
        seenC.add((r['id'],'S'))
        add(r['id'],pref,'statuspos',{}); got+=1; nS+=1
print('missfact',nA,'presfact',nB,'solfact',nC,'ansval',nD,'statuspos',nS)
ok=collections.Counter()
for s,m in zip(texts,tmeta):
    last=dec(enc(s)[-1])
    if m['tag'].endswith('fact'): ok[(m['tag'],last)]+=1
    else: ok[(m['tag'],repr(last))]+=1
print(dict(ok))
print('statuspos coverage:',collections.Counter((m['status'],m['lang']) for m in tmeta if m['tag']=='statuspos').most_common(12))
lens=[len(enc(s)) for s in texts]
print('texts',len(texts),'tokens',sum(lens),'max',max(lens))
json.dump(texts,open(W+'/tf7_texts.json','w'),ensure_ascii=False)
json.dump(tmeta,open(W+'/tf7_meta.json','w'),ensure_ascii=False)
```