```python
import json, collections, os

for fn in ["gen_1.jsonl", "gen_2_original.jsonl", "gen_2_s1.jsonl", "gen_2_s2.jsonl", "gen_2_s4.jsonl"]:
    rows = [json.loads(l) for l in open(fn)]
    print("====", fn, "rows", len(rows))
    print("keys:", sorted(rows[0].keys()))
    # print first row compact
    r = rows[0]
    for k, v in r.items():
        s = str(v)
        print(" ", k, s[:160].replace("\n", "\\n"))
    break
```