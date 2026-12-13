```python
# Hypothesis: Review the findings from gen_1.jsonl and zoo analysis, and check how MLP gate_proj, up_proj, and down_proj changes relate to lm_head / residual stream directions.
with open("gen_1.jsonl") as f:
    gen1 = [json.loads(line) for line in f]

print(f"gen_1 total: {len(gen1)}, correct: {sum(r['correct'] for r in gen1)} ({sum(r['correct'] for r in gen1)/len(gen1):.3f})")
from collections import Counter
by_view = Counter()
by_view_corr = Counter()
failures = Counter()
for r in gen1:
    v = r.get("view", "unknown")
    by_view[v] += 1
    if r["correct"]:
        by_view_corr[v] += 1
    for k_fail in ["invalid_json", "wrong_schema", "wrong_status", "wrong_facts", "wrong_answer", "cut_at_max_tokens"]:
        if r.get(k_fail):
            failures[k_fail] += 1

print("Failures:", dict(failures))
for v in sorted(by_view):
    print(f"  {v:18s}: {by_view_corr[v]:3d}/{by_view[v]:3d} ({by_view_corr[v]/by_view[v]:.3f})")
```