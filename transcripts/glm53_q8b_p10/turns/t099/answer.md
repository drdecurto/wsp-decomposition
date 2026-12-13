```python
# Look at wrong_answer failures in detail
import json
from collections import Counter

WORK = "$WSP_ROOT/wsp/runs/glm53_q8b_p10/work"
with open(f"{WORK}/gen_1.jsonl") as f:
    data = [json.loads(l) for l in f]

wrong_answer = [d for d in data if d.get("failure") == "wrong_answer"]
print(f"wrong_answer failures: {len(wrong_answer)}")

fam_dist = Counter(d["family"] for d in wrong_answer)
print(f"Family distribution: {dict(fam_dist)}")

lang_dist = Counter(d["language"] for d in wrong_answer)
print(f"Language distribution: {dict(lang_dist)}")

d = wrong_answer[0]
print(f"\nExample: id={d['id']}, lang={d['language']}, view={d['view']}, family={d['family']}")
print(f"Expected status: {d['expected_status']}")
print(f"Response: {d['response'][:500]}")
```