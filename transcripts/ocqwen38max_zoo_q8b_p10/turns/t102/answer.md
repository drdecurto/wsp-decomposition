```python
# Hypothesis: the effective mechanism is derivation-first JSON (explanation carries arithmetic before answer); check gold styles and s3 flips to confirm.
import json, collections
work="$WSP_ROOT/wsp/runs/ocqwen38max_zoo_q8b_p10/work"
prac={}
with open("$WSP_ROOT/wsp/practice/practice.jsonl") as f:
    for line in f:
        r=json.loads(line); prac[r["id"]]=r

# gold response style per family
seen=set()
for r in prac.values():
    k=(r["family"], r["language"])
    if r["family"] in ("mean","product","variance","energy") and r["family"] not in seen and r["language"]=="en":
        seen.add(r["family"])
        print("="*70); print(r["family"], r["view"])
        print("GOLD:", r["gold_response"][:500])
        if len(seen)==4: break
```