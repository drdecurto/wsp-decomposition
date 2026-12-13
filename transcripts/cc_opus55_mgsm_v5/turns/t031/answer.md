```python
# Reconstruct state after handoff: list work folder, show notes and summaries of previous passes
import os, json, glob
W='runs/cc_opus55_mgsm_v5/work'
print(sorted(os.listdir(W)))
print(open(f'{W}/notes.md').read()[-3000:])
for f in sorted(glob.glob(f'{W}/gen_*.jsonl')):
    rows=[json.loads(l) for l in open(f)]
    print(f, len(rows), list(rows[0].keys())[:15])
```