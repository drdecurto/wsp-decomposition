```python
# FIX: guard missing goldval; classify value-start paths A vs C with margins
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
    tag=x.get('tag'); gv=x.get('goldval')
    if tag is None or gv is None or '/' not in gv: continue
    if not (tag.startswith('vstart')): continue
    num_ids=enc(gv.split('/')[0])
    f=Fraction(gv); dec_str=format(float(f),'.15g'); dec_ids=enc(dec_str)
    p=nl5[i]-1; ids=ti[i,p,:]; lg=tl[i,p,:]
    t1=int(ids[0])
    if t1==num_ids[0] and dec_ids[0]!=t1: path='frac'
    elif t1==dec_ids[0] and num_ids[0]!=t1: path='dec'
    elif t1==num_ids[0]==dec_ids[0]: path='shared1'
    else: path='other:'+dec1(t1)
    def lp_of(tid):
        w=np.where(ids==tid)[0]; return float(lg[w[0]]) if len(w) else None
    res[tag].append(dict(id=x['id'],gv=gv,path=path,top1=dec1(t1),
        lpn=[lp_of(t) for t in num_ids[:2]], lpd=[lp_of(t) for t in dec_ids[:2]],
        top5=[(dec1(ids[j]),round(float(lg[j]),2)) for j in range(5)]))
for tag in ['vstart_A','vstart_C','vstart_A_int','vstart_C_int','vstart2_A']:
    rs=res.get(tag,[])
    if not rs: continue
    print('=====',tag,len(rs),dict(collections.Counter(r['path'] for r in rs)))
    for r in rs[:10]:
        print('   ',r['gv'],'path',r['path'],'top1',repr(r['top1']),'lp_num',r['lpn'],'lp_dec',r['lpd'])
for tag in ['vstart_A','vstart_C']:
    rs=[r for r in res.get(tag,[]) if r['path']=='dec']
    mg=[(r['lpn'][0] if r['lpn'] and r['lpn'][0] is not None else -99)-(r['lpd'][0] if r['lpd'] and r['lpd'][0] is not None else -99) for r in rs]
    print(tag,'dec-path n=',len(rs),'margin num-dec:',[round(m,2) for m in sorted(mg)])
```