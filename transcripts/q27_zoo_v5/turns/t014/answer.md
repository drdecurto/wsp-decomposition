

```python
# H: per-tensor adapter-delta structure + cross-seed consistency for mined family (v2_mined s42,s1,s2); rank components
import os, json, torch, numpy as np, time
t0=time.time()
a42='v2_mined'; a1='v2_mined_s1'; a2='v2_mined_s2'
tens=adapter_tensors(a42)
print('n tensors', len(tens))
# time 3 loads
tt=time.time()
d0=adapter_delta(a42,tens[0]); d1=adapter_delta(a1,tens[0]); d2=adapter_delta(a2,tens[0])
print('3 loads took %.2f s'%(time.time()-tt), 'shape', tuple(d0.shape))
rows=[]
mean_deltas={}
for i,t in enumerate(tens):
    da=adapter_delta(a42,t)
    db=adapter_delta(a1,t)
    dc=adapter_delta(a2,t)
    # original norm
    orig=load_original(t)
    o_norm=float(orig.norm())
    d3=(da.double()+db.double()+dc.double())/3.0
    m_norm=float(d3.norm())
    # pairwise distance (noise)
    pd=float((da.double()-db.double()).norm())+float((da.double()-dc.double()).norm())+float((db.double()-dc.double()).norm())
    cons = m_norm/(pd/3+1e-9)
    rows.append((t, round(o_norm,3), round(m_norm,4), round(m_norm/(o_norm+1e-9),5), round(cons,3)))
    if i%40==0: print(i, t, '%.1f s'%(time.time()-t0))
rows.sort(key=lambda x:-x[3])
print('\n== top 20 tensors by delta/orig norm (mined consensus) ==')
for r in rows[:20]: print(r)
print('\n== bottom 10 ==')
for r in rows[-10:]: print(r)
# per-layer aggregate: sum of the 7 proj delta norms (use consensus mean norm)
import re
lay=defaultdict(float)
for t,o,m,rat,cons in rows:
    mm=re.match(r'model.layers.(\d+)\.',t); lay[int(mm.group(1))]+=m
print('\n== per-layer consensus delta norm (sum over 7 projs) ==')
for l in sorted(lay): print(l, round(lay[l],3))
# save rows
json.dump(rows, open(WORK+'/mined_per_tensor.json','w'))
print('total %.1f s'%(time.time()-t0))
```