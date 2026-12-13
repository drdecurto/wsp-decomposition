```python
# Hypothesis: the 3 v2_mined seeds (trained on the base model's verified errors) give the cleanest consensus direction; rank tensors by consensus delta size for them.
import os, json, numpy as np, torch, collections, time
work = "$WSP_ROOT/wsp/runs/ocqwen38max_zoo_q8b_p10/work"
mined = ['v2_mined','v2_mined_s1','v2_mined_s2']
names = adapter_tensors(mined[0])
print("tensors per adapter:", len(names))

rows=[]
t0=time.time()
for ni,name in enumerate(names):
    deltas=[]
    for a in mined:
        deltas.append(adapter_delta(a,name))
    D=torch.stack(deltas)               # 3 x out x in
    mean = D.mean(0)
    norms = D.flatten(1).norm(dim=1)
    mnorm = mean.norm()
    align = float((D.flatten(1) @ mean) / (norms * mnorm + 1e-12)).__float__() if mnorm>0 else 0.0
    rows.append((name, float(mnorm), float(align), [float(x) for x in norms]))
rows.sort(key=lambda r:-r[1])
print("elapsed", round(time.time()-t0,1))
print(f"{'name':55s} {'meanNorm':>8s} {'align':>6s}   seed_norms")
for r in rows[:30]:
    print(f"{r[0]:55s} {r[1]:8.3f} {r[2]:6.3f}   {[round(x,2) for x in r[3]]}")
print("\ncurrently edited:", edited())
```