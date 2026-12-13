

Confirmed: gold requires **exact rational strings** (`"2688/29"`, `"5330/9"`), and the model emits **decimals/ints**. Let me split all 273 wrong_answer into "correct value, wrong format" (fixable) vs "genuinely wrong value" by comparing each answer key as an exact rational.

```python
import os, json, pickle
from fractions import Fraction
WORK="$WSP_ROOT/wsp/runs/q27_zoo_v5/work"
gold=pickle.load(open(WORK+"/gold_by_id.pkl","rb"))
O={r['id']:r for r in open(WORK+"/gen_2_original.jsonl")}
O={r['id']:json.loads(l) for l in open(WORK+"/gen_2_original.jsonl")}
def frac(x):
    if x is None: return None
    if isinstance(x,(int,)): return Fraction(x)
    if isinstance(x,(float,)): return Fraction(x)
    x=str(x).strip()
    try:
        if "/" in x: 
            n,d=x.split("/"); return Fraction(int(n),int(d))
        return Fraction(x)
    except Exception:
        return None
def ansdict(resp):
    try:
        return json.loads(resp).get("answer") or {}
    except Exception: return None
wa=[i for i in O if O[i]['failure']=='wrong_answer']
fmt_only=0; val_wrong=0; fmt_and_val=0; unparse=0
ex=[]
for i in wa:
    ga=json.loads(gold[i]['gold_response']).get('answer') or {}
    ma=ansdict(O[i]['response'])
    if ma is None: unparse+=1; continue
    keys=set(ga)|set(ma)
    f=0; v=0
    for k in keys:
        gf=frac(ga.get(k)); mf=frac(ma.get(k))
        if mf is None or gf is None: v+=1; continue
        if mf==gf: pass
        else:
            # same value but diff format? mf/gf are rationals so if != it's a value diff
            v+=1
    # count per-key: if every key matches as rational -> it was format-only (shouldn't happen, since then grader'd pass)
    # We need: for each key, was the string a "number" that equals gold rational? 
    # Redefine: format error = model gave a numeric string/int that EVALUATES to gold rational.
    fmt_keys=0; val_keys=0
    for k in set(ga):
        gf=frac(ga[k]); 
        mv=ma.get(k)
        mf=frac(mv)
        if mf is None:
            val_keys+=1
        elif mf==gf:
            # numeric equal -> but grader said wrong => it was a format mismatch (string "56" vs "56" would pass; so it must be "592.22" vs "5330/9")
            # check string form differs
            if str(mv).strip()!=str(ga[k]).strip():
                fmt_keys+=1
            else:
                pass # identical string but still failed? weird
        else:
            val_keys+=1
    if fmt_keys>0 and val_keys==0: fmt_only+=1
    elif val_keys>0 and fmt_keys==0: val_wrong+=1
    elif val_keys>0 and fmt_keys>0: fmt_and_val+=1
    if len(ex)<6 and fmt_keys>0:
        ex.append((i,O[i]['family'],{k:(ma.get(k),ga[k]) for k in set(ga) if frac(ma.get(k))==frac(ga[k]) and str(ma.get(k)).strip()!=str(ga[k]).strip()}))
print("wrong_answer n=%d:  fmt_only=%d  val_wrong=%d  mixed=%d  unparse=%d"%(len(wa),fmt_only,val_wrong,fmt_and_val,unparse))
print("\nformat-only examples (model -> gold):")
for i,f,d in ex: print("  ",i,f,d)
```