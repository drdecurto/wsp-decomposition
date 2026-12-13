```python
import json, collections

# load practice problems and look at their structure
P = {}
with open("$WSP_ROOT/wsp/practice/practice.jsonl") as f:
    for line in f:
        d = json.loads(line)
        P[d["id"]] = d

print("practice problems:", len(P))

# examine one practice row in full
sample_id = next(iter(P))
d = P[sample_id]
print("keys:", list(d.keys()))
print("prompt messages:")
for m in d["prompt"]:
    print(f"  role={m['role']}: {str(m['content'])[:800]}")
print()
print("gold_response:")
print(json.dumps(d["gold_response"], indent=2, ensure_ascii=False)[:1000])
```