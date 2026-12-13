```python
# Hypothesis: quantify exactly how many boundary/facts failures are due to missing-fact representation (null vs '?' vs omitted) and how many answer failures are close decimals, to choose target.
import json, pathlib, collections, fractions, re

WORK = pathlib.Path("$WSP_ROOT/wsp/runs/ocqwen38max_q8b_p10/work")
PRAC = pathlib.Path("$WSP_ROOT/wsp/practice")
gen=[]
with (WORK/"gen_1.jsonl").open() as f:
    for line in f: gen.append(json.loads(line))
ids={r["id"] for r in gen}
practice={}
with (PRAC/"practice.jsonl").open() as f:
    for line in f:
        row=json.loads(line)
        if row["id"] in ids: practice[row["id"]]=row

def pjson(s):
    try: return json.loads(s)
    except: return None

# Boundary facts missing representation
cnt=collections.Counter()
examples=[]
boundary_recoverable=0
for r in gen:
    if r["view"]!="boundary": continue
    gold=pjson(practice[r["id"]]["gold_response"]); pred=pjson(r["response"])
    if not gold or not pred: continue
    gf=gold.get("facts",{}); pf=pred.get("facts",{})
    bad=False
    for k,gv in gf.items():
        if gv is None:
            pv=pf.get(k, "OMITTED" if k not in pf else pf[k])
            if pv is None:
                cnt["missing_ok_null"]+=1
            elif pv == "?":
                cnt["missing_question"]+=1; bad=True
            elif pv == "OMITTED":
                cnt["missing_omitted"]+=1; bad=True
            else:
                cnt["missing_other"]+=1; bad=True
        else:
            pv=pf.get(k, "OMITTED")
            if str(pv)!=str(gv):
                cnt["present_mismatch"]+=1; bad=True
            else:
                cnt["present_ok"]+=1
    if pred.get("status")==gold.get("status") and not bad and pred.get("answer")==gold.get("answer"):
        boundary_recoverable += 1

print("boundary fact token counts", dict(cnt))
print("boundary rows fully correct except maybe?", boundary_recoverable)

# For boundary wrong_status, categorize family/status
stat=collections.Counter()
for r in gen:
    if r["view"]!="boundary" or r["failure"]!="wrong_status": continue
    gold=pjson(practice[r["id"]]["gold_response"]); pred=pjson(r["response"])
    stat[(r["family"], gold.get("status"), pred.get("status") if pred else "PARSE_FAIL")] += 1
print("\nboundary wrong_status", dict(stat))

# Answer close decimals if exact rational output would fix; simulate replacing any answer value whose float approx equals gold with gold string, keeping status/facts.
def frac_val(x):
    try:
        if isinstance(x,(int,float)): return fractions.Fraction(x).limit_denominator(10**12)
        if isinstance(x,str): return fractions.Fraction(x.strip())
    except: return None

recover_format=0; recover_facts_too=0; total_correctable=0
byfam=collections.Counter()
for r in gen:
    gold=pjson(practice[r["id"]]["gold_response"]); pred=pjson(r["response"])
    if not gold or not pred: continue
    if r["correct"]: continue
    # simulate format-only: if status and facts match, answer values numeric equal within tolerance
    if pred.get("status")==gold.get("status") and pred.get("facts")==gold.get("facts"):
        pa=pred.get("answer",{}); ga=gold.get("answer",{})
        if isinstance(pa,dict) and isinstance(ga,dict) and set(pa)==set(ga):
            ok=True
            for k,gv in ga.items():
                gf=frac_val(gv); pf=frac_val(pa[k])
                if gf is None or pf is None or abs(float(gf-pf)) > 1e-9*max(1,abs(float(gf))):
                    ok=False; break
            if ok:
                recover_format += 1
                byfam[r["family"]] += 1
print("\nrecoverable by answer format only (status+facts already ok):", recover_format, dict(byfam))

# Simulate facts null fix for boundary plus answer format? Count if only facts missing representation wrong.
recover_null=0
for r in gen:
    if r["view"]!="boundary": continue
    gold=pjson(practice[r["id"]]["gold_response"]); pred=pjson(r["response"])
    if not gold or not pred or r["correct"]: continue
    # fix facts by replacing missing with None and present string values if equal?
    pf=dict(pred.get("facts",{}))
    ok=True
    for k,gv in gold.get("facts",{}).items():
        if gv is None:
            pf[k]=None
        else:
            if k not in pf or str(pf[k])!=str(gv): ok=False
    if ok and pred.get("status")==gold.get("status") and pred.get("answer")==gold.get("answer"):
        recover_null += 1
print("boundary recoverable by null facts only:", recover_null)
```