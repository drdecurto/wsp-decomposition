```python

import json

work = "$WSP_ROOT/wsp/runs/glm53_q8b_p10/work"

with open(work + "/gen_1.jsonl") as f:
    gen_results = [json.loads(line) for line in f]

# Look at wrong_answer failures - compare model response vs gold
wrong_answer = [r for r in gen_results if r.get("failure") == "wrong_answer"]

for r in wrong_answer[:5]:
    print("=" * 70)
    print(f"ID: {r['id']}, Family: {r['family']}, Lang: {r['language']}, View: {r['view']}")
    print(f"Expected status: {r['expected_status']}")
    print(f"\nModel response (first 400 chars):\n{r['response'][:400]}")
    print(f"\nModel response (last 300 chars):\n...{r['response'][-300:]}")

```