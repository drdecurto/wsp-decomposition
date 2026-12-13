```
# Diagnose the exact failure mechanism: read actual model responses
import json
from collections import Counter

results = []
with open("$WSP_ROOT/wsp/runs/glm53_q8b_p10/work/gen_1.jsonl") as f:
    for line in f:
        results.append(json.loads(line))

# Failure types distribution
print("=== Failure type distribution ===")
for ft, cnt in sorted(Counter(r.get("failure") for r in results).items(), key=lambda x: -x[1]):
    print(f"  {str(ft):25s} {cnt}")

# Look at a few actual responses to understand what's happening
print("\n=== Sample responses (first 400 chars each) ===")
for i in [0, 5, 10, 50, 100]:
    r = results[i]
    print(f"--- id={r['id']} view={r['view']} lang={r['language']} ---")
    resp = r.get("response", "")
    print(f"finish_reason: {r.get('finish_reason')}, completion_tokens: {r.get('completion_tokens')}")
    print(f"response[:400]: {resp[:400]}")
    print()
```