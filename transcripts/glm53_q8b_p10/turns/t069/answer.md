```python
# Diagnose the exact failure mechanism from generation pass 1
import json
from collections import Counter

results = []
with open("$WSP_ROOT/wsp/runs/glm53_q8b_p10/work/gen_1.jsonl") as f:
    for line in f:
        results.append(json.loads(line))

print("n =", len(results))
print("\n=== Failure types ===")
for ft, cnt in Counter(r.get("failure") for r in results).most_common():
    print(f"  {str(ft):30s} {cnt:4d}")

print("\n=== finish_reason ===")
for fr, cnt in Counter(r.get("finish_reason") for r in results).most_common():
    print(f"  {str(fr):30s} {cnt:4d}")

print("\n=== completion_tokens stats ===")
cts = [r.get("completion_tokens") for r in results if r.get("completion_tokens") is not None]
if cts:
    print(f"  min={min(cts)} max={max(cts)} mean={sum(cts)/len(cts):.1f}")

print("\n=== Sample responses ===")
for i in [0, 5, 10, 50, 100, 200]:
    if i >= len(results):
        break
    r = results[i]
    print(f"\n--- idx={i} id={r.get('id')} view={r.get('view')} lang={r.get('language')} ---")
    print(f"finish_reason={r.get('finish_reason')} completion_tokens={r.get('completion_tokens')}")
    resp = r.get("response", "")
    print(f"response[:400]: {resp[:400]}")
```