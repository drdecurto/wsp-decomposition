```python
# Look at failures in detail
import json, collections

WORK = "$WSP_ROOT/wsp/runs/glm53_q8b_p10/work"
gen_data = []
with open(WORK + "/gen_1.jsonl") as f:
    for line in f:
        gen_data.append(json.loads(line))

failures = [r for r in gen_data if not r["correct"]]
print(f"Total failures: {len(failures)}")

# Breakdown by failure type
fail_types = collections.Counter(r["failure"] for r in failures)
print(f"Failure types: {dict(fail_types)}")

# Look at wrong_answer failures in detail
wrong_answer = [r for r in failures if r["failure"] == "wrong_answer"]
print(f"\nWrong answer count: {len(wrong_answer)}")

for i, r in enumerate(wrong_answer[:5]):
    print(f"\n{'='*70}")
    print(f"ID: {r['id']}")
    print(f"Family: {r['family']}, View: {r['view']}, Language: {r['language']}")
    print(f"Response: {r['response'][:600]}")
```