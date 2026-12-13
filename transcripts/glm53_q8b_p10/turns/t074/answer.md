```
# Analyze what the grader expects: compare model responses to gold responses
import json
from collections import Counter

results = []
with open("$WSP_ROOT/wsp/runs/glm53_q8b_p10/work/gen_1.jsonl") as f:
    for line in f:
        results.append(json.loads(line))

practice = {}
with open("$WSP_ROOT/wsp/practice/practice.jsonl") as f:
    for line in f:
        p = json.loads(line)
        practice[p["id"]] = p

# Examine gold responses vs model responses for wrong_answer cases
wa = [r for r in results if r.get("failure") == "wrong_answer"]
print(f"wrong_answer failures: {len(wa)}")

# Compare model vs gold for several cases
for i in [0, 1, 2, 5, 10]:
    if i >= len(wa):
        break
    r = wa[i]
    p = practice[r["id"]]
    print(f"\n{'='*70}")
    print(f"view={r['view']} lang={r['language']} family={p['family']}")
    print(f"MODEL ANSWER:\n{r['response']}")
    print(f"\nGOLD ANSWER:\n{p['gold_response']}")
    print(f"\nPROBLEM:\n{p['prompt'][1]['content'][:300]}")
```