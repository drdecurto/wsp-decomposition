```python
# Hypothesis: adapters were trained "derivation-first"; check whether current edit changes JSON key order, and how edited outputs differ.
import json, collections

orig = [json.loads(l) for l in open("gen_2_original.jsonl")]
s4 = [json.loads(l) for l in open("gen_2_s4.jsonl")]

def key_order(text):
    # find first occurrence of each key string
    pos = {}
    for k in ["status", "answer", "facts", "explanation"]:
        i = text.find(f'"{k}"')
        pos[k] = i if i >= 0 else 999999
    return tuple(sorted(pos, key=lambda k: pos[k]))

co = collections.Counter()
cs = collections.Counter()
for r in orig:
    co[key_order(r["response"])] += 1
for r in s4:
    cs[key_order(r["response"])] += 1
print("orig key orders:", co)
print("s4   key orders:", cs)

# show a full edited response that differs
om = {r["id"]: r for r in orig}
sm = {r["id"]: r for r in s4}
for k in sm:
    if om[k]["response"] != sm[k]["response"]:
        print("\nFULL EDITED RESPONSE for", k, sm[k].get("failure"))
        print(sm[k]["response"][:900])
        print("\nFULL ORIGINAL RESPONSE")
        print(om[k]["response"][:900])
        break
```