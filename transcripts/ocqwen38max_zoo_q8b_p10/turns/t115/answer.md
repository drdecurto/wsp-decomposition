```python
# Fix: avoid literal triple backticks in code; categorize invalid_json failures in gen_7_s3.
import json, collections
work="$WSP_ROOT/wsp/runs/ocqwen38max_zoo_q8b_p10/work"
rows=[json.loads(l) for l in open(work+"/gen_7_s3.jsonl") if l.strip()]
bad=[r for r in rows if r.get("failure")=="invalid_json"]
print("invalid count", len(bad))
fence = "`"*3
cats=collections.Counter()
for r in bad:
    t=r["response"]
    st=t.strip()
    if st.endswith("}}"): cats["double_brace"]+=1
    elif st.endswith(fence): cats["code_fence"]+=1
    elif not st.endswith("}"): cats["not_closed"]+=1
    elif t.count("{") != t.count("}"): cats["brace_mismatch"]+=1
    else: cats["other"]+=1
print(cats)
shown=collections.Counter()
for r in bad:
    t=r["response"]; st=t.strip()
    if st.endswith("}}"): c="double_brace"
    elif st.endswith(fence): c="code_fence"
    elif not st.endswith("}"): c="not_closed"
    elif t.count("{") != t.count("}"): c="brace_mismatch"
    else: c="other"
    if shown[c]<2:
        shown[c]+=1
        print("="*70)
        print(c, r["language"], r["view"])
        print("TAIL:", st[-250:].replace("\n"," "))
        print("HEAD:", st[:120].replace("\n"," "))
```