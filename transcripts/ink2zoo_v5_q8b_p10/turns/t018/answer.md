```python
# Compute delta norms vs original, and cross-seed delta cosines (factored form)
import numpy as np, torch, json, math, itertools, collections
ads=ADAPTERS
ts=adapter_tensors('v2_random')
norms=np.load('/tmp/norms.npy')  # 13 x 252
idx={a:i for i,a in enumerate(ads)}
# original norms (float32 loads) - load each tensor once
orig_norm=np.zeros(len(ts))
for i,t in enumerate(ts):
    w=load_original(t)
    orig_norm[i]=float(w.float().norm())
ratio=norms/orig_norm[None,:]
# aggregate by layer and type
def parse(t):
    parts=t.split('.')
    layer=int(parts[2]); kind='.'.join(parts[3:])
    return layer,kind
agg=collections.defaultdict(list)
for i,t in enumerate(ts):
    layer,kind=parse(t)
    agg[kind].append(i)
print('relative delta norm by tensor type (mean over 36 layers, mean over adapters):')
for kind,iis in sorted(agg.items()):
    print(kind, 'mean ratio %.4f'%ratio[:,iis].mean(), 'max %.4f'%ratio[:,iis].max())
# by layer
for layer in [0,6,12,18,24,30,35]:
    iis=[i for i,t in enumerate(ts) if parse(t)[0]==layer]
    print('layer',layer, 'mean ratio %.4f'%ratio[:,iis].mean())
# cosine between deltas across seeds, factored
def dcos(a,b,t):
    Ba,Aa,sa=adapter_factors(a,t); Bb,Ab,sb=adapter_factors(b,t)
    Ba=Ba.float();Aa=Aa.float();Bb=Bb.float();Ab=Ab.float()
    M=Ba.T@Bb  # 16x16
    G=Aa@Ab.T  # 16x16
    dot=float((M*G).sum())*sa*sb
    na=float(Ba.norm()*Aa.norm())*sa; nb=float(Bb.norm()*Ab.norm())*sb
    return dot/(na*nb+1e-12)
for pair in [('v2_random','v2_random_s1'),('v2_random','v2_random_s2'),('v2_random_s1','v2_random_s2'),('v2_mined','v2_mined_s1'),('v2_mined','v2_mined_s2'),('v4c_8b_s1','v4c_8b_s2'),('v4c_8b_s2','v4c_8b_s3'),('v2_random','v2_mined'),('v2_random','v3_random'),('v2_mined','v3_mined'),('v2_random','v2_translated'),('v2_random','v2_no_counterfactual'),('v2_random','v4c_8b_s1')]:
    cs=[dcos(pair[0],pair[1],t) for t in ts]
    print(pair, 'mean cos %.3f  median %.3f  min %.3f  max %.3f'%(np.mean(cs),np.median(cs),np.min(cs),np.max(cs)))
```