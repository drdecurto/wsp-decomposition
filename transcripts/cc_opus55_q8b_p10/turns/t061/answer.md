```python
# Check current state: edited tensors vs best_1, and pass-7 failure breakdown
import os, json, torch, collections
W='runs/cc_opus55_q8b_p10/work'
print(sorted(os.listdir(W))[:60])
print(edited())
for k in ['original','edited']:
    p=f'{W}/gen_7_{k}.jsonl'
    if os.path.exists(p):
        rows=[json.loads(l) for l in open(p)]
        print(k,len(rows),list(rows[0].keys())[:12])
```