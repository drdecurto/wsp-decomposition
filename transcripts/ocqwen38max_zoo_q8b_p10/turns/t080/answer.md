```python
# Hypothesis: wrong_answer failures have specific formula/format patterns by family; inspect response contents and compare to problem facts.
import json, collections, re
W="$WSP_ROOT/wsp/runs/ocqwen38max_zoo_q8b_p10/work"
rows=[json.loads(l) for l in open(f"{W}/gen_1.jsonl")]

# collect one wrong_answer per family for quick inspection
seen=set(); samples=[]
for r in rows:
    if r.get("failure")=="wrong_answer" and r["family"] not in seen:
        seen.add(r["family"]); samples.append(r)

for r in samples:
    print("\n===", r["family"], r["view"], r["language"], "id", r["id"])
    print(repr(r["response"][:500]))

# Also count answer numeric form: does response use decimals vs fractions?
def answer_form(resp):
    try:
        obj=json.loads(resp)
    except Exception:
        return "invalid"
    ans=obj.get("answer",{})
    if not isinstance(ans,dict): return "nonsdict"
    forms=set()
    for k,v in ans.items():
        if isinstance(v,str):
            if "/" in v: forms.add("frac")
            elif "." in v: forms.add("dec")
            else: forms.add("int")
        elif isinstance(v,(int,float)): forms.add("num")
        else: forms.add(type(v).__name__)
    return "+".join(sorted(forms)) if forms else "empty"

byfam_form=collections.defaultdict(collections.Counter)
for r in rows:
    if not r["correct"] and r.get("failure")=="wrong_answer":
        byfam_form[r["family"]][answer_form(r["response"])]+=1
print("\nwrong_answer answer form by family:")
for fam,c in byfam_form.items():
    print(f"  {fam:10s}", dict(c))
```