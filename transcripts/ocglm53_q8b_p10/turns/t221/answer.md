```python
# Build diagnostic texts (pass 6): decision points cut exactly after the ':' token of facts keys (missing vs present),
# answer value starts, status positions. Save texts+meta for a teacher-forced pass with all-layer hidden states & mlp_act.
import json, collections, re, os
W='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work'
P='$WSP_ROOT/wsp/practice/practice.jsonl'
prac={}
for l in open(P):
    r=json.loads(l); prac[r['id']]=r
def enc(s): return tok.encode(s).ids
def dec(x): return tok.decode([int(x)])
COLON=enc('":')[0] if len(enc('":'))==1 else None
print('": single token?',COLON, repr(dec(COLON)) if COLON else None)
held=set(json.load(open(W+'/heldout_groups.json')))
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
print('gen rows total',len(gens))
def chat_text(d,prefix):
    return ('<|im_start|>system\n'+d['prompt'][0]['content']+'<|im_end|>\n<|im_start|>user\n'
            +d['prompt'][-1]['content']+'<|im_end|>\n<|im_start|>assistant\n<think>\n\n</think>\n\n'+prefix)
def gold(d): return json.loads(d['gold_response'])
def cut_after_colon(t,key):
    # find '"key":' inside facts object; return cut index right after colon, or None
    m=re.search(r'"'+re.escape(key)+r'"\s*:',t)
    if not m: return None
    return m.end()
texts=[];tmeta=[]
def add(pid,prefix,tag,extra=None):
    d=prac[pid]
    s=chat_text(d,prefix)
    texts.append(s); mm={'id':pid,'tag':tag,'group':d['group_id'],'held':d['group_id'] in held,
                         'fam':d['family'],'lang':d['language'],'view':d['view'],'status':gold(d)['status']}
    mm.update(extra or {}); tmeta.append(mm)
# A: missing-fact decision (boundary rows, model's own prefix); B: present-fact decision (same rows)
random_state=0
seenA=set(); nA=0; nB=0; bA=0
for r in gens:
    if r['view']!='boundary': continue
    d=prac[r['id']]; g=gold(d)
    t=r['response']
    fm=re.search(r'"facts"\s*:\s*\{',t)
    if not fm: continue
    # keys in model order
    keys=[mk.group(1) for mk in re.finditer(r'"([\w_]+)"\s*:',t[fm.end():fm.end()+400])]
    miss=[k for k in keys if k in g['facts'] and g['facts'][k] is None]
    pres=[k for k in keys if k in g['facts'] and g['facts'][k] is not None]
    if miss:
        k=miss[0]; c=cut_after_colon(t,k)
        if c is None: continue
        pref=t[:c]
        key=(r['id'],pref)
        if key in seenA: continue
        seenA.add(key)
        if len(enc(chat_text(d,pref)))>1500: continue
        if nA<180: add(r['id'],pref,'missfact',{'key':k,'variant':r['v']}); nA+=1
        if pres and nB<70:
            k2=pres[0]; c2=cut_after_colon(t,k2)
            if c2 and len(enc(chat_text(d,t[:c2])))<1500:
                add(r['id'],t[:c2],'presfact',{'key':k2,'variant':r['v']}); nB+=1
print('A missfact',nA,'B presfact',nB)
# C: solved rows, facts key decision (present); D: solved rows answer value start; S: status position
nC=0;nD=0;nS=0; seenC=set()
for r in gens:
    d=prac[r['id']]; g=gold(d)
    if r['view']!='boundary' and g['status']=='solved' and r['expected_status']=='solved':
        t=r['response']; fm=re.search(r'"facts"\s*:\s*\{',t)
        if fm:
            km=re.search(r'"([\w_]+)"\s*:',t[fm.end():fm.end()+200])
            if km and nC<50:
                c=fm.end()+km.end()
                if len(enc(chat_text(d,t[:c])))<1500:
                    add(r['id'],t[:c],'solfact',{'key':km.group(1)}); nC+=1
            # D: answer value start: "answer": {  "key": "
            am=re.search(r'"answer"\s*:\s*\{',t)
            if am and nD<40:
                km2=re.search(r'"([\w_]+)"\s*:\s*"',t[am.end():am.end()+120])
                if km2:
                    c=am.end()+km2.end()
                    if t[c-1]=='"' and len(enc(chat_text(d,t[:c])))<1500:
                        add(r['id'],t[:c],'ansval',{'key':km2.group(1)}); nD+=1
    # S: status position for all statuses
    if nS<40:
        t=r['response']
        sm=re.search(r'\{\s*\n?\s*"status"\s*:\s*"',t)
        if sm:
            pref=t[:sm.end()]
            # dedupe by id
            kk=(r['id'],'S')
            if kk not in seenC:
                seenC.add(kk)
                if len(enc(chat_text(d,pref)))<1500:
                    add(r['id'],pref,'statuspos',{}); nS+=1
print('C solfact',nC,'D ansval',nD,'S statuspos',nS)
# verify last token of each text is COLON for fact texts, ' "' for ansval/statuspos
ok=collections.Counter()
for s,m in zip(texts,tmeta):
    ids=enc(s); last=dec(ids[-1])
    if m['tag'] in ('missfact','presfact','solfact'): ok[(m['tag'],last==':')]+=1
    else: ok[(m['tag'],repr(last))]+=1
print('last-token check:',dict(ok))
lens=[len(enc(s)) for s in texts]
print('n texts',len(texts),'total tokens',sum(lens),'max len',max(lens))
json.dump(texts,open(W+'/tf7_texts.json','w'),ensure_ascii=False)
json.dump(tmeta,open(W+'/tf7_meta.json','w'),ensure_ascii=False)
print('tags:',collections.Counter(m['tag'] for m in tmeta))
print('heldout share:',collections.Counter((m['tag'],m['held']) for m in tmeta))
```