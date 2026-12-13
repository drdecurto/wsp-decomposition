```python
# Inspect H/E variant solved rows (forms, value-right, explanation content) + keypos margins in fwd_5 + key tokenizations
import json, collections, re, numpy as np
from fractions import Fraction
W='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work'
P='$WSP_ROOT/wsp/practice/practice.jsonl'
prac={}
for l in open(P): 
    r=json.loads(l); prac[r['id']]=r
def gold(d): return json.loads(d['gold_response'])
def enc(s): return tok.encode(s).ids
def dec(x): return tok.decode([int(x)])
def attach(gen_file, meta_file):
    rs=[json.loads(l) for l in open(W+'/'+gen_file)]
    m=json.load(open(W+'/'+meta_file))
    occ=collections.defaultdict(int); key2v={}
    for x in m:
        k=(x['id'],occ[x['id']]); key2v[k]=x['v']; occ[x['id']]+=1
    occ2=collections.defaultdict(int)
    for r in rs:
        k=(r['id'],occ2[r['id']]); occ2[r['id']]+=1; r['v']=key2v.get(k,'?')
    return rs
g4=attach('gen_4.jsonl','pv2b_meta.json')
def to_rat(v):
    try:
        s=str(v).strip().replace(' ','')
        if re.fullmatch(r'-?\d+',s): return Fraction(int(s))
        if re.fullmatch(r'-?\d+/\d+',s):
            n,d=s.split('/'); return Fraction(int(n),int(d))
        if re.fullmatch(r'-?\d*\.\d+',s): return Fraction(s)
        return None
    except Exception: return None
for v in ['H','E']:
    rows=[r for r in g4 if r['v']==v and r['expected_status']=='solved']
    st=collections.Counter(); expl_has_frac=0; ans_copies_expl=0
    for r in rows:
        g=gold(prac[r['id']]); gv=list(g['answer'].values())[0]; gr=to_rat(gv)
        try: m=json.loads(r['response']); mv=list(m['answer'].values())[0]; ex=str(m.get('explanation',''))
        except Exception: st['unparse']+=1; continue
        s=str(mv); form='int' if re.fullmatch(r'-?\d+',s) else ('frac' if re.fullmatch(r'-?\d+/\d+',s) else ('dec' if re.fullmatch(r'-?\d*\.\d+',s) else 'other'))
        vr = gr is not None and to_rat(mv) is not None and gr==to_rat(mv)
        st[(form,vr)]+=1
        if '/' in ex: expl_has_frac+=1
        if s in ex: ans_copies_expl+=1
    print('variant',v,'n',len(rows),dict(st),'| expl has /:',expl_has_frac,'| ans appears in expl:',ans_copies_expl)
# samples of H correct and H wrong
def show(v,n=4,only_wrong=False):
    c=0
    for r in g4:
        if r['v']!=v or r['expected_status']!='solved': continue
        ok=r['correct'] in (True,'True')
        if only_wrong and ok: continue
        if not only_wrong and not ok: continue
        g=gold(prac[r['id']])
        print(f'--- {v} {"OK" if ok else "WRONG"} fam={r["family"]} gold={list(g["answer"].values())[0]}')
        print('   ',r['response'][:430].replace('\n',' | '))
        c+=1
        if c>=n: break
print('===== H correct samples'); show('H',4)
print('===== H wrong samples'); show('H',4,only_wrong=True)
# keypos margins from fwd_5
F=W+'/fwd_5'
tmeta=json.load(open(W+'/tf5_meta.json')); texts=json.load(open(W+'/tf5_texts.json'))
m5=json.load(open(F+'/meta.json')); s=m5['n_tokens']
nl=[int(x) for x in (s.strip('[]').split(',') if isinstance(s,str) else np.asarray(s).ravel())]
tki=np.load(F+'/topk_ids.npy',mmap_mode='r'); tkl=np.load(F+'/topk_logprobs.npy',mmap_mode='r')
for tag in ['keypos_A','keypos_E','keypos_H','keypos_A2','keypos4_E']:
    idxs=[i for i,x in enumerate(tmeta) if x['tag']==tag]
    if not idxs: continue
    cnt=collections.Counter(); best={}
    for i in idxs:
        p=nl[i]-1; ids=tki[i,p,:]; lg=tkl[i,p,:]
        for k in range(20):
            t=dec(ids[k]); cnt[t]+=1; best[t]=max(best.get(t,-99),float(lg[k]))
    print(f'{tag} n={len(idxs)} tail={texts[idxs[0]][-30:]!r}')
    print('   ',[(t,c,round(best[t],1)) for t,c in cnt.most_common(8)])
# tokenizations
for s2 in ['answer','explanation','facts','"answer','"explanation','"facts','\n  "','  "']:
    print(repr(s2),enc(s2),[dec(x) for x in enc(s2)])
```