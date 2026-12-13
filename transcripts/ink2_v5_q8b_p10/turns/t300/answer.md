```python
import json, re
from fractions import Fraction
from collections import Counter
W = "$WSP_ROOT/wsp/runs/ink2_v5_q8b_p10/work"
prac = "$WSP_ROOT/wsp/practice_v2/practice.jsonl"
idmap = {}
with open(prac) as f:
    for l in f:
        r = json.loads(l); idmap[r["id"]] = r
rows = [json.loads(l) for l in open(W+"/gen_1.jsonl")]
close = 0
far = 0
ex = []
ex_far=[]
for r in rows:
    if r['failure'] != 'wrong_answer': continue
    gold = json.loads(idmap[r['id']]['gold_response'])
    try:
        out = json.loads(r['response'])
    except Exception: continue
    oa, ga = out.get('answer'), gold.get('answer')
    if not isinstance(oa, dict) or set(oa)!=set(ga): continue
    ok_all=True; any_close=False
    for k in ga:
        try:
            fg = Fraction(str(ga[k])); fa = Fraction(str(oa[k]))
        except Exception:
            ok_all=False; break
        if fa != fg:
            ok_all=False
            try:
                if abs(float(fa) - float(fg)) / max(1e-9, abs(float(fg))) < 1e-2:
                    any_close=True
            except Exception: pass
            break
    if ok_all: close+=1  # actually rational equal; shouldn't happen
    elif any_close:
        close+=1
        ex.append((r['id'], ga, oa))
    else:
        far+=1
        if len(ex_far)<5: ex_far.append((r['id'], ga, oa, r['family']))
print("close (rounded-ish):", close, "far:", far)
for e in ex[:10]: print("CLOSE", e)
for e in ex_far: print("FAR", e)
```