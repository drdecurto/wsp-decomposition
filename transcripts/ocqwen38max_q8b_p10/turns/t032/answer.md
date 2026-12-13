```python
# Hypothesis: gen_1.jsonl and diag_meta.json contain previous diagnostics; inspect their schema to recover findings before using more forward passes.
import json, pathlib, collections, itertools, textwrap

WORK = pathlib.Path("$WSP_ROOT/wsp/runs/ocqwen38max_q8b_p10/work")

# Inspect first gen row schema and example
with (WORK/"gen_1.jsonl").open() as f:
    rows = [json.loads(line) for line in itertools.islice(f, 3)]
for i,r in enumerate(rows):
    print(f"--- gen row {i} keys:", sorted(r.keys()))
    for k in ["id","family","language","view","grade","grading","ok","failures","text","response"]:
        if k in r:
            v = r[k]
            if isinstance(v, str): v = v[:200]
            print(" ", k, ":", v)

# Look for grading keys anywhere in first 50 rows
keys=collections.Counter(); gradekeys=collections.Counter(); failcounts=collections.Counter(); status_counts=collections.Counter()
with (WORK/"gen_1.jsonl").open() as f:
    for line in itertools.islice(f, 50):
        r=json.loads(line)
        keys.update(r.keys())
        g = r.get("grade") or r.get("grading")
        if isinstance(g, dict):
            gradekeys.update(g.keys())
            for ft in g.get("failure_types", []): failcounts[ft]+=1
            status_counts[g.get("status")]+=1
print("\nkeys first50:", dict(keys))
print("gradekeys:", dict(gradekeys))
print("failure counts:", dict(failcounts))
print("status counts:", dict(status_counts))

# Split and diag files
for name in ["split.json","diag_ids.json"]:
    p = WORK/name
    data = json.loads(p.read_text())
    print("\n", name, type(data).__name__)
    if isinstance(data, dict):
        for k,v in data.items():
            if isinstance(v, list):
                print(" ", k, "list len", len(v), "sample", v[:5])
            elif isinstance(v, dict):
                print(" ", k, "dict keys", list(v.keys())[:20])
            else:
                print(" ", k, v)
    elif isinstance(data, list):
        print(" len", len(data), "sample", data[:5])

# diag_meta maybe large; inspect structure
p = WORK/"diag_meta.json"
dm = json.loads(p.read_text())
print("\ndiag_meta type", type(dm).__name__)
if isinstance(dm, dict):
    print("keys:", list(dm.keys())[:50])
    for k in list(dm.keys())[:10]:
        v=dm[k]
        if isinstance(v, dict):
            print(" ", k, "dict keys", list(v.keys())[:20])
        elif isinstance(v, list):
            print(" ", k, "list len", len(v), "sample", v[:3])
        else:
            print(" ", k, str(v)[:200])
elif isinstance(dm, list):
    print("len", len(dm), "sample", dm[:3])
```