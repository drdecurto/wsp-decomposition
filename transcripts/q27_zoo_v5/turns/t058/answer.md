

The hard families fail on **systematic wrong formulas** (mean ignores weights; variance wrong formula; product doesn't apply the x²y objective) — genuine competence gaps, exactly what fine-tuning targets. The mined direction is my best competence signal but its top‑8 (from 3 mined seeds only) may contain tensors where the mined adapters disagree with the others, diluting competence and leaving format noise. Let me build a **purer, more robust** direction: sign‑agreement across all 13 adapters (rank‑16 LoRA deltas), per tensor. This is free analysis.

```python
import os, json, numpy as np, torch
from collections import defaultdict
# adapter list + top consensus tensors
try:
    from kernel_server import ADAPTERS, ZOO_INFO  # may not be importable
except: 
    pass
# ADAPTERS/ZOO_INFO are in G namespace per spec; use globals
AD = globals().get('ADAPTERS'); ZI = globals().get('ZOO_INFO')
print("ADAPTERS:", list(AD) if AD else "MISSING")
if ZI:
    for a in AD: print("  ",a,"::",ZI.get(a,{}).get('description','')[:90])
cons=json.load(open("$WSP_ROOT/wsp/runs/q27_zoo_v5/work/consensus_all.json"))
# top 40 by mean|delta|
zc=defaultdict(list)
for k in cons:
    for e in cons[k]:
        zc[e[0]].append(e[3])  # d = delta magnitude
top=sorted(zc.items(), key=lambda x:-np.mean(x[1]))[:40]
names=[t[0] for t in top]
print("\ntop40 tensors by mean|delta|; will test sign-agreement across adapters")
json.dump(names, open("$WSP_ROOT/wsp/runs/q27_zoo_v5/work/top40_names.json","w"))
print(names[0], "...")
```