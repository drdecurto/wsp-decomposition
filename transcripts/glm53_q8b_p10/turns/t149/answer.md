```python
import json, collections

W = "$WSP_ROOT/wsp/runs/glm53_q8b_p10/work"
rows = [json.loads(l) for l in open(W + "/gen_1.jsonl")]

# categorize failures
fails = [r for r in rows if not r["correct"]]
cat = collections.Counter(r.get("failure") for r in fails)
print("failure categories:", dict(cat))

# sample one failing example per category to understand
for f in cat:
    print(f"\n{'='*60}\nFAILURE: {f}")
    for r in fails:
        if r.get("failure") == f:
            print(f"family={r['family']} view={r['view']} lang={r['language']}")
            print(f"response: {r['response'][:500]}")
            print(f"finish_reason: {r['finish_reason']}, completion_tokens: {r['completion_tokens']}")
            break
```