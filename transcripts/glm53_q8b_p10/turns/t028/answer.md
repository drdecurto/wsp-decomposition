```python
# Rebuild a proper stratified sample directly from practice rows, save to file
import json, random
from collections import defaultdict

PATH = "$WSP_ROOT/wsp/practice/practice.jsonl"
WORK = "$WSP_ROOT/wsp/runs/glm53_q8b_p10/work"
rows = []
with open(PATH) as f:
    for line in f:
        line = line.strip()
        if not line: continue
        rows.append(json.loads(line))

random.seed(1234)
cells = defaultdict(list)
for r in rows:
    cells[(r["view"], r["language"])].append(r)

views = ['base', 'paraphrase', 'distractor', 'boundary', 'context_academic', 'context_business', 'expansion', 'counterfactual']
langs = sorted(set(r["language"] for r in rows))

sample = []
for v in views:
    for l in langs:
        for r in cells[(v, l)]:
            sample.append(r)
            break

ids = [r["id"] for r in sample]
with open(WORK + "/sample_ids.json", "w") as f:
    json.dump(ids, f)
print("sample size:", len(ids))
fwd = {"type": "generate", "model": "original", "problems": ids}
s = json.dumps(fwd, separators=(",", ":"))
print("len:", len(s))
print(s)
```
