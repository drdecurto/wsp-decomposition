```python
# Hypothesis: strength-3 gains are offset by 31 invalid_json; categorize those invalid outputs (extra brace, truncation, key quoting) to find the secondary failure mechanism.
import json, collections, re
work="$WSP_ROOT/wsp/runs/ocqwen38max_zoo_q8b_p10/work"
rows=[json.loads(l) for l in open(work+"/gen_7_s3.jsonl") if l.strip()]
bad=[r for r in rows if r.get("failure")=="invalid_json"]
print("invalid count", len(bad))
cats=collections.Counter()
for r in bad:
    t=r["response"]
    if t.endswith("}}"): cats["double_brace"]+=1
    elif t.endswith("```"): cats["code_fence"]+=1
    elif not t.strip().endswith("}"): cats["not_closed"]+=1
    elif t.count("{")>1 and t.count("}")==t.count("{"): cats["multiple_objects"]+=1
    else: cats["other"]+=1
print(cats)
# show three examples of each category (short)
shown=collections.Counter()
for r in bad:
    t=r["response"]
    c="other"
    if t.endswith("}}"): c="double_brace"
    elif not t.strip().endswith("}"): c="not_closed"
    if shown[c]<2:
        shown[c]+=1
        print("="*70)
        print(c, r["language"], r["view"])
        print(t[-350:].replace("\n"," "))
```