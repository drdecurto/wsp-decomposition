```python
# Hypothesis: s3's net +3.8pp hides a contract-breaking side effect; localize which problems improved/degraded and why.
import json, collections

orig = {r["id"]: r for r in map(json.loads, open("gen_3_original.jsonl"))}
s3 = {r["id"]: r for r in map(json.loads, open("gen_3_s3.jsonl"))}

wr, rw = [], []
for k in orig:
    if not orig[k]["correct"] and s3[k]["correct"]: wr.append(k)
    if orig[k]["correct"] and not s3[k]["correct"]: rw.append(k)

print("wrong->right:", len(wr), collections.Counter(s3[k]["view"] for k in wr))
print("right->wrong:", len(rw), collections.Counter(orig[k]["view"] for k in rw), collections.Counter(s3[k]["failure"] for k in rw))

print("\nwrong->right details:")
for k in wr:
    print(" ", orig[k]["view"], orig[k]["language"], orig[k]["family"], "| orig_fail", orig[k]["failure"], "| s3 correct")

print("\nright->wrong details:")
for k in rw:
    print(" ", orig[k]["view"], orig[k]["language"], orig[k]["family"], "| s3_fail", s3[k]["failure"])
    print("   s3 resp:", repr(s3[k]["response"][:180]))

# Among invalid_json at s3, how many had wrong_answer at orig?
inv = [k for k in s3 if s3[k].get("failure") == "invalid_json"]
print("\ninvalid_json s3 count", len(inv), "orig failures:", collections.Counter(orig[k]["failure"] for k in inv))
# parse? check if removing trailing brace would fix
import re
fixable = 0
for k in inv:
    t = s3[k]["response"].strip()
    try:
        json.loads(t); fixable += 1; continue
    except Exception: pass
    if t.endswith("}}"):
        try:
            json.loads(t[:-1]); fixable += 1; continue
        except Exception: pass
print("trivially brace-fixable:", fixable)
```