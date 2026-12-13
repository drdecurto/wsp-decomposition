```python
# FIX: use tok.encode(...).ids
import json, collections, numpy as np
W='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work'
tf5m=json.load(open(W+'/tf5_meta.json')); tf5t=json.load(open(W+'/tf5_texts.json'))
m5=json.load(open(W+'/fwd_5/meta.json')); s=m5['n_tokens']
nl5=[int(x) for x in (s.strip('[]').split(',') if isinstance(s,str) else np.asarray(s).ravel())]
ti=np.load(W+'/fwd_5/topk_ids.npy',mmap_mode='r'); tl=np.load(W+'/fwd_5/topk_logprobs.npy',mmap_mode='r')
def dec(x): return tok.decode([int(x)])
QM=tok.encode('?').ids[0]; NULL=2921
print('? id',QM,'null id',NULL)
fm=[i for i,x in enumerate(tf5m) if x['tag']=='fact_missing']
bad=[]; gaps=[]
for i in fm:
    p=nl5[i]-1
    ids=ti[i,p,:]; lg=tl[i,p,:]
    nj=np.where(ids==NULL)[0]; qj=np.where(ids==QM)[0]
    ln=float(lg[nj[0]]) if len(nj) else -99.
    lq=float(lg[qj[0]]) if len(qj) else -99.
    gaps.append(ln-lq)
    if dec(ids[0])!='null': bad.append((i,dec(ids[0]),round(ln,2),round(lq,2)))
print('n fact_missing',len(fm),'top1!=null:',len(bad))
for b in bad: print('  ',tf5m[b[0]]['tag'],'top1',repr(b[1]),'lp_null',b[2],'lp_?',b[3])
print('gap sorted:',[round(g,2) for g in sorted(gaps)])
byidall={r['id']:r for r in [json.loads(l) for l in open('$WSP_ROOT/wsp/practice/practice.jsonl')]}
for i in fm:
    x=tf5m[i]; pr=byidall[x['id']]
    p=nl5[i]-1; ids=ti[i,p,:]; lg=tl[i,p,:]
    nj=np.where(ids==NULL)[0]
    print(x['tag'],x.get('key'),pr['language'],pr['view'],'lp_null',round(float(lg[nj[0]]),2) if len(nj) else None,'tail:',repr(tf5t[i][-50:]))
```