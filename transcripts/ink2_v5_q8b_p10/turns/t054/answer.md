```python
# Hypothesis check: many wrong answers may be rounded decimals of the correct value
import json
from fractions import Fraction
base='$WSP_ROOT/wsp/practice_v2/practice.jsonl'
byid={json.loads(l)['id']: json.loads(l) for l in open(base)}
rows=[json.loads(l) for l in open('$WSP_ROOT/wsp/runs/ink2_v5_q8b_p10/work/gen_1.jsonl')]

def gold_fracs(g):
    try:
        gj=json.loads(g); return {k: Fraction(str(v)) for k,v in gj['answer'].items()}
    except Exception: return None

def out_fracs(o):
    try:
        oj=json.loads(o); d={}
        for k,v in oj.get('answer',{}).items():
            s=str(v).strip()
            try: d[k]=Fraction(s)
            except Exception:
                try: d[k]=Fraction(str(float(s)))
                except Exception: d[k]=None
        return d
    except Exception: return None

approx=0; exactmatch=0; wrongval=0; unparseable=0; keymismatch=0
approx_ids=[]
for r in rows:
    if r['failure']!='wrong_answer': continue
    gf=gold_fracs(byid[r['id']]['gold_response']); of=out_fracs(r['response'])
    if gf is None or of is None: unparseable+=1; continue
    if set(gf)!=set(of): keymismatch+=1; continue
    if any(v is None for v in of.values()): unparseable+=1; continue
    re_l=[]
    for k in gf:
        a=gf[k]; b=of[k]
        if a==b: re_l.append(0.0); continue
        try: re_l.append(abs(float(a)-float(b))/max(1.0,abs(float(a))))
        except Exception: re_l.append(9)
    if all(x==0 for x in re_l): exactmatch+=1; continue
    if max(re_l)<1e-6: approx+=1; approx_ids.append(r['id'])
    else: wrongval+=1
print('wrong_answer total', sum(1 for r in rows if r['failure']=='wrong_answer'))
print('exact-as-rationals', exactmatch, 'decimal-approximation', approx, 'wrong-value', wrongval, 'unparseable', unparseable, 'keymismatch', keymismatch)
```