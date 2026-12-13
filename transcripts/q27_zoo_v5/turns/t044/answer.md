

35/273 wrong_answer (≈8% of problems) are right‑value‑wrong‑format (decimal vs exact rational) — a real output‑contract lever, mostly `rate`/`affine`. But 238 are genuinely‑wrong values (the hard math). Before choosing a lever, I must verify the **family→test mapping** — the task's 3 test families (journey/rate, integer production, compound interest) vs the 9 families I saw in gen_2. Let me characterize the practice data and what my 440 "both" problems actually are.

```python
import os, json
from collections import Counter, defaultdict
P="$WSP_ROOT/wsp/practice_v2/practice.jsonl"
WORK="$WSP_ROOT/wsp/runs/q27_zoo_v5/work"
fam_split=defaultdict(Counter); fam_keys=defaultdict(set); fam_views=defaultdict(set)
n=0
for l in open(P):
    r=json.loads(l); n+=1
    f=r['family']; s=r['split']
    fam_split[s][f]+=1
    if s=='practice':
        fam_views[f].add(r['view'])
        g=json.loads(r['gold_response']); fam_keys[f].add(','.join(sorted((g.get('answer') or {}).keys())))
print("rows",n)
print("\n== split x family ==")
for s in fam_split:
    print(s, dict(fam_split[s]))
print("\n== practice families: views & answer keys ==")
for f in fam_keys:
    print("  %-12s views=%d  anskeys=%s"%(f,len(fam_views[f]),list(fam_keys[f])[:4]))
# what are gen_2 440 problems?
ids=[json.loads(l)['id'] for l in open(WORK+"/gen_2_original.jsonl")]
idset=set(ids)
print("\ngen_2 n=",len(ids))
cnt=Counter()
for l in open(P):
    r=json.loads(l)
    if r['id'] in idset: cnt[(r['split'],r['family'])]+=1
print("gen_2 split/family:",dict(cnt))
```