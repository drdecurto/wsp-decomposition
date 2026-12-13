```python
# Fix alignment formula: flatten mean before dot product; rank tensors by consensus delta size over 3 mined-seed adapters.
import numpy as np, torch, time
mined = ['v2_mined','v2_mined_s1','v2_mined_s2']
names = adapter_tensors(mined[0])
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
    align = float((D.flatten(1) @ mean.flatten()) / (norms * mnorm + 1e-12)) if mnorm>0 else 0.0
    rows.append((name, float(mnorm), float(align), [float(x) for x in norms]))
rows.sort(key=lambda r:-r[1])
print("elapsed", round(time.time()-t0,1))
print(f"{'name':55s} {'meanNorm':>8s} {'align':>6s}   seed_norms")
for r in rows[:30]:
    print(f"{r[0]:55s} {r[1]:8.3f} {r[2]:6.3f}   {[round(x,2) for x in r[3]]}")
print("\ncurrently edited:", edited())
```