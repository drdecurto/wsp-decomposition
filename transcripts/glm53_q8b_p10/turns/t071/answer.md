```
# Understand the wrong_answer mechanism: read full responses
import json
from collections import Counter

results = []
with open("$WSP_ROOT/wsp/runs/glm53_q8b_p10/work/gen_1.jsonl") as f:
    for line in f:
        results.append(json.loads(line))

# Focus on wrong_answer failures
wa = [r for r in results if r.get("failure") == "wrong_answer"]
print(f"wrong_answer failures: {len(wa)}")

# Read full responses to understand the mechanism
for i in [0, 1, 2, 3]:
    r = wa[i]
    print(f"\n{'='*70}")
    print(f"view={r['view']} lang={r['language']} family={r['family']}")
    print(f"id={r['id']}")
    print(f"finish_reason={r.get('finish_reason')} completion_tokens={r.get('completion_tokens')}")
    print(f"\nFULL RESPONSE:\n{r['response']}")
```