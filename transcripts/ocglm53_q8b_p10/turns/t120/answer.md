```python
# Hypothesis: value_wrong splits into "close" (botched long division, right value) vs "far" (wrong reasoning).
import json, collections
from fractions import Fraction
from decimal import Decimal
W='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work'
PR=[json.loads(l) for l in open('$WSP_ROOT/wsp/practice/practice.jsonl')]
PM={r['id']:r for r in PR}
print('SYSTEM+USER sample:')
print(PR[0]['prompt'][0]['content'][:700])
print('USER:')
print(PR[0]['prompt'][1]['content'][:500])
def parsev(v):
    s=str(v).strip().strip('"')
    try:
        if '/' in s: return Fraction(s)
        return Fraction(Decimal(s))
    except Exception: return None
rows=[json.loads(l) for l in open(W+'/gen_1.jsonl')]
cat=collections.Counter()
for r in rows:
    if r['failure']!='wrong_answer': continue
    g=json.loads(PM[r['id']]['gold_response'])
    try: m=json.loads(r['response'])
    except Exception: m={}
    gv=g.get('answer') or {}; mv=m.get('answer') or {}
    if set(gv)!=set(mv): cat['key_mismatch']+=1; continue
    for k in gv:
        a=parsev(gv[k]); b=parsev(mv[k])
        if a is None or b is None: cat['unparseable']+=1
        elif a==b: cat['exact']+=1
        else:
            rel=abs(float(a)-float(b))/max(1e-9,abs(float(a)))
            if rel<1e-6: cat['fmt_only']+=1
            elif rel<0.02: cat['close(<2%)']+=1
            elif rel<0.2: cat['near(2-20%)']+=1
            else: cat['far']+=1
print('answer-value error categories (per key):', dict(cat))
# does the model EVER emit fractions?
frac=collections.Counter()
for r in rows:
    try: m=json.loads(r['response'])
    except Exception: continue
    for k,v in (m.get('answer') or {}).items():
        s=str(v)
        frac['slash' if '/' in s else ('int' if s.lstrip('-').isdigit() else 'dec')]+=1
print('model answer formats:', dict(frac))
# correct rows: what format?
frac2=collections.Counter()
for r in rows:
    if not r['correct']: continue
    m=json.loads(r['response'])
    for k,v in (m.get('answer') or {}).items():
        s=str(v); frac2['slash' if '/' in s else ('int' if s.lstrip('-').isdigit() else 'dec')]+=1
print('correct-row answer formats:', dict(frac2))
```