```python
# Build a stratified random sample of 512 fresh practice ids across (language x view) cells
import json, random, collections
random.seed(123)
used = set()
for f in ["sample_ids.json","sweep_ids.json","sample_A.json","sample_C.json"]:
    try: used.update(json.load(open(f)))
    except Exception: pass
cells = collections.defaultdict(list)
with open("$WSP_ROOT/wsp/practice_v2/practice.jsonl") as fh:
    for line in fh:
        d = json.loads(line)
        if d.get("split") != "practice": continue
        if d["id"] in used: continue
        cells[(d["language"], d["view"])].append(d["id"])
keys = sorted(cells)
print("cells", len(keys), "total fresh", sum(len(v) for v in cells.values()))
per = 512 // len(keys)
rem = 512 - per * len(keys)
sel = []
for i, k in enumerate(keys):
    take = per + (1 if i < rem else 0)
    sel.extend(random.sample(cells[k], min(take, len(cells[k]))))
random.shuffle(sel)
print("selected", len(sel))
json.dump(sel, open("fresh_ids.json","w"))
cnt = collections.Counter(k for k in [tuple(x) for x in []])
```