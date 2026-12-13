```python
# BLOCK A: fwd_5 value-start analysis — which path (fraction vs decimal) does the model take under A vs C, and with what margin
import json, collections, numpy as np
from fractions import Fraction
W='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work'
tf5m=json.load(open(W+'/tf5_meta.json'))
m5=json.load(open(W+'/fwd_5/meta.json')); s=m5['n_tokens']
nl5=[int(x) for x in (s.strip('[]').split(',') if isinstance(s,str) else np.asarray(s).ravel())]
ti=np.load(W+'/fwd_5/topk_ids.npy',mmap_mode='r'); tl=np.load(W+'/fwd_5/topk_logprobs.npy',mmap_mode='r')
def enc(x): return tok.encode(x).ids
def dec1(x): return tok.decode([int(x)])
res=collections.defaultdict(list)
for i,x in enumerate(tf5m):
    tag=x['tag']
    if not (tag.startswith('vstart') and not tag.endswith('int')): continue
    gv=x['goldval']
    if '/' not in gv: continue
    num_ids=enc(gv.split('/')[0])[:3]
    f=Fraction(gv); dec_str=format(float(f),'.15g')
    dec_ids=enc(dec_str)[:3]
    p=nl5[i]-1; ids=ti[i,p,:]; lg=tl[i,p,:]
    top1=int(ids[0])
    # path classification by first tokens
    def match_pref(pref):
        for k in (3,2,1):
            if list(ids[:1])==pref[:1] and all(int(ids[j])==pref[j] for j in range(min(k,len(pref))) if j<1): pass
        return None
    t1=top1
    path=None
    if t1==num_ids[0] and t1!=dec_ids[0]: path='frac'
    elif t1==dec_ids[0] and t1!=num_ids[0]: path='dec'
    elif t1==num_ids[0]==dec_ids[0]:
        # look at 2nd token in topk
        t2=[int(ids[j]) for j in range(20)]
        path='shared1'
    else: path='other:'+dec1(t1)
    # margin: lp of best numerator token vs best decimal token in topk
    def lp_of(tid):
        w=np.where(ids==tid)[0]
        return float(lg[w[0]]) if len(w) else None
    lpn=[lp_of(t) for t in num_ids[:2]]
    lpd=[lp_of(t) for t in dec_ids[:2]]
    res[tag].append(dict(id=x['id'],gv=gv,path=path,top1=dec1(t1),lpn=lpn,lpd=lpd,
        top5=[(dec1(ids[j]),round(float(lg[j]),2)) for j in range(5)]))
for tag in ['vstart_A','vstart_C','vstart2_A']:
    if tag not in res: continue
    rs=res[tag]
    c=collections.Counter(r['path'] for r in rs)
    print('=====',tag,len(rs),dict(c))
    # for dec-path rows: margin top1 vs numerator first token
    for r in rs[:14]:
        print('  ',r['gv'],'path',r['path'],'top1',repr(r['top1']),'lp_num',r['lpn'],'lp_dec',r['lpd'])
# margin stats for dec-path A rows
for tag in ['vstart_A','vstart_C']:
    rs=[r for r in res.get(tag,[]) if r['path']=='dec']
    if rs:
        mg=[ (r['lpn'][0] if r['lpn'][0] is not None else -99) - (r['lpd'][0] if r['lpd'][0] is not None else -99) for r in rs]
        print(tag,'dec-path n=',len(rs),'margin(num-dec) sorted:',[round(m,2) for m in sorted(mg)])
```