

Decisive clean result for the current 8-tensor mined-MLP edit:
- **Paired n=512: +1.17 pp (SE 0.48 → Δ/SE ≈ 2.4), wrong→right = 6, right→wrong = 0.**
- Zero new invalid_json, zero new wrong_schema, cut_at_max_tokens 8→6. Gains concentrated in ar (+9.4), es (+2.7), ru (+5.1), ctx_academic (+3.1), base (+1.6). A small but real, strictly-positive, zero-regression "math reasoning" direction.

Before spending passes, let me quantify (free) how much of the remaining `wrong_answer` is *right-value/wrong-string* (rational format) vs truly-wrong math, to decide whether a stronger sweep or a format-focused move is worth a pass.

```python
# Analyze gen_7 (clean 512): decompose wrong_answer into format-only vs truly-wrong; check mined edit effect per bucket
import json, os, pickle, ast, math
from fractions import Fraction
from collections import Counter, defaultdict
WORK = "$WSP_ROOT/wsp/runs/q27_zoo_v5/work"
gold=pickle.load(open(WORK+"/gold_by_id.pkl","rb"))
def getd(rid):
    v=gold[rid]
    if isinstance(v,str):
        try: v=ast.literal_eval(v)
        except: v=None
    return v
def gold_resp(rid):
    d=getd(rid); g=d.get('gold_response') if d else None
    if isinstance(g,str):
        try: g=json.loads(g)
        except: g={'_raw':g}
    return g

def to_frac(x):
    if x is None: return None
    if isinstance(x,(int,float)): 
        try: return Fraction(x).limit_denominator(10**6)
        except: return None
    if isinstance(x,str):
        s=x.strip()
        try: return Fraction(s)
        except: return None
    return None

def loadl(f): return [json.loads(l) for l in open(os.path.join(WORK,f)) if l.strip()]

def analyze(rows):
    cats=Counter()
    for r in rows:
        f=r['failure']
        if f=='wrong_answer':
            g=gold_resp(r['id'])
            try: m=json.loads(r['response'])
            except: cats['wa_unparse']+=1; continue
            ga=g.get('answer') if isinstance(g,dict) else None
            ma=m.get('answer') if isinstance(m,dict) else None
            # compare key by key
            match=True; anykey=False
            if isinstance(ga,dict) and isinstance(ma,dict) and ga:
                for k,v in ga.items():
                    anykey=True
                    if to_frac(ma.get(k))!=to_frac(v): match=False;break
            elif isinstance(ma,dict) and not ga: match=False
            cats['wa_value_right_fmt' if match and anykey else 'wa_value_wrong']+=1
        else:
            cats[f]+=1
    return cats

for f in ["gen_7_original.jsonl","gen_7_edited.jsonl"]:
    rows=loadl(f)
    print(f, dict(analyze(rows)))
```