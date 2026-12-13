```python
# Inspect saved edits, notes, and paired generation outcomes to identify what the current ablation changed.
import os, json, glob, torch, numpy as np, pandas as pd
W='$WSP_ROOT/wsp/runs/ockimi_del_v5/work'
print('files', [os.path.basename(x) for x in glob.glob(W+'/*')][:80])
print(open(W+'/notes.md').read()[-4000:])
for name in edited():
    cur=load(name); orig=load_original(name)
    m=(cur==0)&(orig!=0)
    print(name, int(m.sum()), 'neurons', torch.where(m.any(1))[0].tolist())
for a,b in [('original',W+'/gen_4_original.jsonl'),('s1',W+'/gen_4_s1.jsonl')]:
    rows=[json.loads(x) for x in open(b)]
    print(a, len(rows), rows[0].keys())
    print(json.dumps(rows[0],ensure_ascii=False)[:600])
```