

```python
# Reconstruct history from pass result files: pass2 both-pair and sweep pass accuracies
import json, os
WORK = "$WSP_ROOT/wsp/runs/q27_zoo_v5/work"

def loadl(p):
    out=[]
    for line in open(p):
        line=line.strip()
        if line: out.append(json.loads(line))
    return out

# structure of gen_2 files
for f in ["gen_2_original.jsonl","gen_2_edited.jsonl"]:
    rows=loadl(os.path.join(WORK,f))
    print(f, "n=",len(rows), "keys=", sorted(rows[0].keys())[:15])
    print("  sample:", {k: rows[0][k] for k in list(rows[0])[:6] if not isinstance(rows[0][k], (list,dict))})
```