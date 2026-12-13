```python
# Hypothesis: invalid_json responses at strength 3 are consistently valid JSON plus one trailing extra brace; quantify and inspect wrong_schema.
import json, collections, os
W="$WSP_ROOT/wsp/runs/ocqwen38max_zoo_q8b_p10/work"
PRAC="$WSP_ROOT/wsp/practice/practice.jsonl"
rows=[json.loads(l) for l in open(f"{W}/gen_5_s3.jsonl")]
need={r["id"] for r in rows}
gold={}
with open(PRAC) as f:
    for line in f:
        o=json.loads(line)
        if o["id"] in need: gold[o["id"]]=o["gold_response"]; need.discard(o["id"])
        if not need: break

def grade(resp,g):
    try: r=json.loads(resp)
    except Exception: return "invalid_json"
    try: gobj=json.loads(g)
    except Exception: return "bad_gold"
    if not isinstance(r,dict) or set(r.keys())!={"status","answer","facts","explanation"}: return "wrong_schema"
    return r

pat=collections.Counter()
inv=[r for r in rows if grade(r["response"],gold[r["id"]])=="invalid_json"]
print("invalid count", len(inv))
for r in inv:
    t=r["response"].rstrip()
    ok0=False; extra=0
    for k in range(0,4):
        cand=t if k==0 else t[:-k]
        try:
            json.loads(cand); ok0=True; extra=k; break
        except Exception: continue
    pat[(ok0,extra,t.count("{"),t.count("}"),len(t))]+=1
print(pat)

# inspect a few raw ends
for r in inv[:5]:
    t=r["response"].rstrip()
    print("\nID", r["id"], r["view"], r["language"])
    print("end:", repr(t[-120:]))
    print("brace counts", t.count("{"), t.count("}"))

# wrong_schema examples
ws=[r for r in rows if isinstance(grade(r["response"],gold[r["id"]]),dict)==False and grade(r["response"],gold[r["id"]])=="wrong_schema"]
print("\nwrong_schema count", len(ws))
for r in ws[:4]:
    print("\nWS", r["id"], r["view"], r["language"])
    print(repr(r["response"][:400]))
```