```python
# Hypothesis: many wrong_answer failures are formatting (decimal/expression instead of exact fraction) rather than arithmetic; quantify closeness of predicted decimals to gold rationals.
import json, pathlib, collections, re, fractions, math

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

def parse_json(s):
    try: return json.loads(s)
    except: return None

def frac_from_string(s):
    s=s.strip()
    try:
        if '/' in s:
            a,b=s.split('/')
            return fractions.Fraction(int(a), int(b))
        if re.fullmatch(r"[-+]?\d+", s): return fractions.Fraction(int(s))
        # decimal
        return fractions.Fraction(s)
    except:
        return None

def classify_pred_value(v):
    if isinstance(v,(int,float)): return "number_typed"
    if not isinstance(v,str): return "other"
    s=v.strip()
    if re.fullmatch(r"[-+]?\d+", s): return "int_string"
    if '/' in s and re.fullmatch(r"[-+]?\d+\s*/\s*[-+]?\d+", s.replace(' ','')): return "fraction_string"
    if re.fullmatch(r"[-+]?\d*\.\d+([eE][-+]?\d+)?", s): return "decimal_string"
    if re.search(r"[\+\-\*/\^]", s): return "expression"
    return "other_string"

close_tol = 1e-9
stats=collections.Counter()
examples=[]
family_format=collections.defaultdict(collections.Counter)
for r in gen:
    if r["failure"] != "wrong_answer": continue
    pred=parse_json(r["response"]); gold=parse_json(practice[r["id"]]["gold_response"])
    if not pred or not gold: stats["unparsable"]+=1; continue
    pa=pred.get("answer",{}); ga=gold.get("answer",{})
    if not isinstance(pa, dict): stats["answer_not_dict"]+=1; continue
    # inspect keys
    extra = set(pa)-set(ga); missing=set(ga)-set(pa)
    if extra or missing:
        stats["key_mismatch"]+=1
    for k,gv in ga.items():
        if k not in pa: continue
        pv=pa[k]
        ctype=classify_pred_value(pv)
        stats[ctype]+=1
        family_format[r["family"]][ctype]+=1
        gfrac=frac_from_string(str(gv)) if isinstance(gv,str) else None
        if gfrac is None: continue
        pfrac=None
        if ctype in ("int_string","fraction_string","decimal_string"):
            pfrac=frac_from_string(str(pv))
        elif ctype=="number_typed":
            try: pfrac=fractions.Fraction(pv).limit_denominator(10**12)
            except: pass
        if pfrac is not None:
            if pfrac == gfrac:
                stats["exact_equal_but_fail"]+=1
            else:
                try:
                    diff=abs(float(pfrac-gfrac))
                    rel=diff / max(1.0, abs(float(gfrac)))
                    if rel < 1e-8:
                        stats["numeric_close_not_exact"]+=1
                        if len(examples)<20: examples.append((r["family"], k, str(pv)[:80], str(gv)[:80], float(gfrac), float(pfrac)))
                    else:
                        stats["numeric_far"]+=1
                except: stats["numeric_compare_fail"]+=1
        else:
            stats["pred_not_numeric"]+=1
            if len(examples)<30 and ctype in ("expression","other_string"): examples.append((r["family"], k, str(pv)[:80], str(gv)[:80], None, None))

print("wrong_answer rows", sum(1 for r in gen if r["failure"]=="wrong_answer"))
print(dict(stats.most_common()))
print("\nby family format:")
for fam,cnt in family_format.items():
    print(fam, dict(cnt.most_common()))
print("\nexamples close/expr:")
for ex in examples[:20]: print(ex)
```