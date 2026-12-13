```python
# Hypothesis: many wrong_answer failures are FORMAT (model emits decimal when gold is an exact rational); count gold-answer "has fraction" vs correctness and inspect matched-value cases.
import json, collections, re
from fractions import Fraction
work="$WSP_ROOT/wsp/runs/ocqwen38max_zoo_q8b_p10/work"
orig=[json.loads(l) for l in open(work+"/gen_5_original.jsonl") if l.strip()]
prac={}
with open("$WSP_ROOT/wsp/practice/practice.jsonl") as f:
    for line in f:
        r=json.loads(line); prac[r["id"]]=r

def parse_ans(s):
    try:
        j=json.loads(s)
        a=j.get("answer",{})
        return a if isinstance(a,dict) else {}
    except: return {}

# categorize gold answers: contain "/" (fraction) or not
stat=collections.Counter()
match_value=0; total_wrong_answer=0
for r in orig:
    g=prac.get(r["id"],{})
    gold=parse_ans(g.get("gold_response","{}"))
    has_frac=any("/" in str(v) for v in gold.values())
    fam=r["family"]
    if r["correct"]:
        stat[(fam,"correct","frac" if has_frac else "int")]+=1
    else:
        stat[(fam,"wrong","frac" if has_frac else "int")]+=1
    if r.get("failure")=="wrong_answer":
        total_wrong_answer+=1
        # does model value equal gold numerically?
        mod=parse_ans(r["response"])
        same=True; cnt=0
        for k,v in gold.items():
            cnt+=1
            mv=mod.get(k)
            try:
                if Fraction(str(v)) != Fraction(str(mv)): same=False
            except: same=False
        if same and cnt>0: match_value+=1

print("wrong_answer total", total_wrong_answer, "of which numerically-equal-but-format-diff:", match_value)
# print table
fams=sorted(set(k[0] for k in stat))
print(f"{'family':12s} {'corr_frac':>9s} {'corr_int':>8s} {'wrong_frac':>10s} {'wrong_int':>9s}")
for fam in fams:
    print(f"{fam:12s} {stat[(fam,'correct','frac')]:9d} {stat[(fam,'correct','int')]:8d} {stat[(fam,'wrong','frac')]:10d} {stat[(fam,'wrong','int')]:9d}")
```