```python
import json, os
work = os.getcwd()
for f in ["gen_1.jsonl", "gen_2_original.jsonl", "gen_2_s0.5.jsonl", "gen_2_s1.jsonl", "gen_2_s2.jsonl", "gen_2_s4.jsonl"]:
    p = os.path.join(work, f)
    n = sum(1 for _ in open(p))
    print(f, n, "lines")
print()
print(open(os.path.join(work, "sample_ids.json")).read()[:500])
print()
print(open(os.path.join(work, "sweep_ids.json")).read()[:500])
```