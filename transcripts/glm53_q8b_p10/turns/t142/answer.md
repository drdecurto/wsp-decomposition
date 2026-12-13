```python
import json

W = "$WSP_ROOT/wsp/runs/glm53_q8b_p10/work"
rows = [json.loads(l) for l in open(W + "/gen_1.jsonl")]

# Look at a few failing examples to understand failure modes
fails = [r for r in rows if not r["correct"]]
print("=== Sample failing responses ===\n")
for r in fails[:6]:
    print(f"--- id={r['id'][:12]} family={r['family']} view={r['view']} lang={r['language']} failure={r.get('failure')}")
    print(f"response: {r['response'][:500]}")
    print()
```