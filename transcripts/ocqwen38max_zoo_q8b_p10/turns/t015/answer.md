```python
import json, numpy as np, collections
res = json.load(open("runs/ocqwen38max_zoo_q8b_p10/work/consensus_svd_scalars.json"))

rows = []
for nm, v in res.items():
    S12 = np.array(v[:12]); tot = v[-1]
    rows.append((nm, S12, tot))

# top tensors by tot
top = sorted(rows, key=lambda x: -x[2])[:25]
for nm, S12, tot in top:
    conc = S12[:4].sum() / tot
    print(f"{nm:60s} tot={tot:7.2f} top4/tot={conc:.2f}  s1..s4=" + " ".join(f"{x:.2f}" for x in S12[:4]))
```