```python
import json, collections, re

W = "$WSP_ROOT/wsp/runs/glm53_q8b_p10/work"
rows = [json.loads(l) for l in open(W + "/gen_1.jsonl")]

# find rows where response is very long (indicating looping)
long_rows = [r for r in rows if len(r["response"]) > 3000]
print(f"long responses (>3000 chars): {len(long_rows)}")
for r in long_rows[:3]:
    print(f"family={r['family']} view={r['view']} lang={r['language']}")
    print(f"failure={r.get('failure')}")
    print(f"finish_reason: {r.get('finish_reason')}")
    print(f"response: {r['response'][:400]}")
    print()
```