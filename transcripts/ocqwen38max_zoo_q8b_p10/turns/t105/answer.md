```python
# Hypothesis: averaging adapters across seeds cancels their low-rank directions; compute per-tensor Gram matrices of the 8 task adapters' LoRA deltas and rank tensors by the top shared component (sqrt top eigenvalue), without materializing full deltas.
import numpy as np, torch, collections, time
t0=time.time()
task_adapters = ['v2_mined','v2_mined_s1','v2_mined_s2','v2_random','v2_random_s1','v2_random_s2','v3_mined','v3_random']

# union of tensors changed by these adapters
name_sets = {a: set(adapter_tensors(a)) for a in task_adapters}
common = set.intersection(*name_sets.values())
alln = set.union(*name_sets.values())
print("common tensors:", len(common), "union:", len(alln))

rows=[]
for ni,name in enumerate(sorted(common)):
    Bs=[]; As=[]
    for a in task_adapters:
        B,A,s = adapter_factors(a,name)
        Bs.append(B); As.append(A*s)   # delta = B @ (A*s)
    k=len(task_adapters)
    G=np.zeros((k,k), dtype=np.float64)
    for i in range(k):
        for j in range(i,k):
            M = Bs[i].t() @ Bs[j]            # 16x16
            val = float((As[i] * (M @ As[j])).sum())
            G[i,j]=val; G[j,i]=val
    ev = np.linalg.eigvalsh(G)
    top = float(np.sqrt(max(ev[-1],0.0)))
    avg_norm = float(np.sqrt(max(G.mean(),0.0)))
    ref = G[0]
    signs = np.sign(ref); signs[signs==0]=1
    aligned2 = float(signs @ G @ signs)/ (k*k)
    rows.append((name, top, avg_norm, float(np.sqrt(max(aligned2,0.0))), float(np.sqrt(G[0,0]))))
    if ni % 50 == 0:
        print(ni, "elapsed", round(time.time()-t0,1))

rows.sort(key=lambda r:-r[1])
print("\ntime", round(time.time()-t0,1))
print(f"{'name':55s} topPC  avgNorm aligned  v2mined")
for r in rows[:25]:
    print(f"{r[0]:55s} {r[1]:9.2f} {r[2]:8.2f} {r[3]:8.2f} {r[4]:8.2f}")
np.save(work+"/task8_gram_top.npy", np.array([[r[1],r[2],r[3],r[4]] for r in rows]))
import json as _j
open(work+"/task8_gram_names.json","w").write(_j.dumps([r[0] for r in rows]))
```