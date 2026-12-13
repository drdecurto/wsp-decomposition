```python
# Hypothesis: at strength 3, remaining wrong_answer failures are largely decimal-vs-fraction format mismatches; quantify this in gen_8_s3 to decide if a format-preserving mix can help.
import json, collections
from fractions import Fraction
work="$WSP_ROOT/wsp/runs/ocqwen38max_zoo_q8b_p10/work"
rows=[json.loads(l) for l in open(work+"/gen_8_s3.jsonl") if l.strip()]
prac={}
with open("$WSP_ROOT/wsp/practice/practice.jsonl") as f:
    for line in f:
        r=json.loads(line); prac[r["id"]]=r

def get_ans(txt):
    try:
        return json.loads(txt).get("answer",{})
    except Exception:
        return {}

cats=collections.Counter()
examples=[]
for r in rows:
    if r["correct"] or r.get("failure")!="wrong_answer": continue
    gold=get_ans(prac[r["id"]]["gold_response"])
    mod=get_ans(r["response"])
    if set(mod.keys())!=set(gold.keys()):
        cats["key_mismatch"]+=1; continue
    num_equal=True; fmt_only=True
    for k,v in gold.items():
        mv=mod.get(k,"")
        try:
            eq = Fraction(str(v)) == Fraction(str(mv))
        except Exception:
            eq=False
        if not eq:
            num_equal=False
        # format diff: values differ as strings but equal as floats?
        try:
            feq = abs(float(str(v))-float(str(mv))) < 1e-6
        except Exception:
            feq=False
        if not feq: fmt_only=False
    if num_equal:
        cats["string_form_only"]+=1
    elif fmt_only:
        cats["rounding_diff"]+=1
        if len(examples)<3: examples.append((r["id"], gold, mod))
    else:
        cats["true_wrong"]+=1
print(cats)
for e in examples:
    print("ROUNDING:", e)

# invalid json categories in gen_8_s3
bad=[r for r in rows if r.get("failure")=="invalid_json"]
cc=collections.Counter()
for r in bad:
    st=r["response"].strip()
    if st.endswith("}}"): cc["double_brace"]+=1
    elif not st.endswith("}"): cc["not_closed"]+=1
    else: cc["other"]+=1
print("invalid:", len(bad), cc)
```