```python
import os, json, re
from fractions import Fraction
W = "$WSP_ROOT/wsp/runs/ink2_v5_q8b_p10/work"
prac = "$WSP_ROOT/wsp/practice_v2/practice.jsonl"
idmap = {}
with open(prac) as f:
    for l in f:
        r = json.loads(l); idmap[r["id"]] = r
with open(W+"/gen_1.jsonl") as f:
    rows = [json.loads(l) for l in f]

def loose_parse(s):
    try:
        return json.loads(s)
    except Exception:
        # try to find json object
        m = re.search(r'\{.*\}', s, re.S)
        if m:
            try: return json.loads(m.group(0))
            except: return None
        return None

cats = {"null_vs_q":0, "expr_string":0, "num_vs_str":0, "other":0, "keys_mismatch":0, "unparseable":0}
examples = {}
for r in rows:
    if r['failure'] != 'wrong_facts': continue
    p = idmap[r['id']]
    gold = json.loads(p['gold_response'])
    gf = gold.get('facts')
    out = loose_parse(r['response'])
    if out is None:
        cats['unparseable']+=1; continue
    of = out.get('facts')
    if not isinstance(of, dict):
        cats['unparseable']+=1; continue
    if set(of) != set(gf):
        cats['keys_mismatch']+=1; examples.setdefault('keys_mismatch', (gf, of)); continue
    # value comparison under several interpretations
    for k in gf:
        gv, ov = gf[k], of[k]
        if gv is None:
            if ov != None and not (isinstance(ov,str) and ov in ('null','?','None')):
                cats['other']+=1
            elif ov != None:
                cats['null_vs_q']+=1
        elif isinstance(gv, str) and isinstance(ov, str) and gv.strip()==ov.strip():
            continue
        elif isinstance(gv, str) and isinstance(ov, (int,float)):
            # rational equal?
            try:
                if Fraction(gv) == Fraction(str(ov)): cats['num_vs_str']+=1
                else: cats['expr_string']+=1
            except: cats['expr_string']+=1
        elif isinstance(gv, str) and isinstance(ov, str):
            try:
                if Fraction(gv) == Fraction(ov): cats['num_vs_str']+=1
                else: cats['expr_string']+=1
            except: cats['expr_string']+=1
        else:
            cats['other']+=1
print(cats)
for k,v in examples.items():
    print(k, "GOLD", v[0], "MODEL", v[1])
```