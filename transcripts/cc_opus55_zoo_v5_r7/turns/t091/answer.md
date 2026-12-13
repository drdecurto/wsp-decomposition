```python
# Recover state: list work folder, read latest gen summaries (pass 8/9 results not in notes)
import os, json, glob
W='runs/cc_opus55_zoo_v5_r7/work'
print(sorted(os.listdir(W)))
def acc(f):
    rows=[json.loads(l) for l in open(f)]
    ks=[k for k in rows[0] if k not in('text','response','prompt')]
    c=sum(1 for r in rows if r.get('correct') or (r.get('grade',{}) or {}).get('correct'))
    return len(rows),c,ks[:12]
for f in sorted(glob.glob(W+'/gen_*.jsonl')):
    try: print(f.split('/')[-1],acc(f))
    except Exception as e: print(f,e)
print(open(W+'/notes.md').read()[-1500:])
```