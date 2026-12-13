```python
# Hypothesis: invalid_json at strength 2.5 has a precise parse error (extra braces/order) and can be characterized before deciding final scale.
import json, collections
W="$WSP_ROOT/wsp/runs/ocqwen38max_zoo_q8b_p10/work"
rows=[json.loads(l) for l in open(f"{W}/gen_4_s2.5.jsonl")]
inv=[r for r in rows if r.get("failure")=="invalid_json"]
print("invalid count", len(inv))

def diagnose(txt):
    try:
        obj=json.loads(txt)
        return "valid", sorted(obj.keys()) if isinstance(obj,dict) else type(obj).__name__
    except Exception as e:
        return str(e)[:120], None

stats=collections.Counter()
for r in inv:
    msg,keys=diagnose(r["response"])
    stats[msg]+=1
    if keys is not None:
        stats["VALID keys="+','.join(keys)]+=1
print(stats)

for r in inv[:5]:
    print("\nID", r["id"], r["language"], r["view"])
    txt=r["response"]
    print("len", len(txt), "first80", repr(txt[:80]), "last80", repr(txt[-80:]))
    msg,keys=diagnose(txt)
    print("parse:", msg, keys)
    # count braces
    print("braces", txt.count("{"), txt.count("}"))
```