```python
# Classify failure modes: parse responses vs gold, check rational vs decimal, unquoted numbers
import json, re, os, collections, math
from fractions import Fraction
work='$WSP_ROOT/wsp/runs/ink2zoo_v5_q8b_p10/work'
base='$WSP_ROOT'
rows=[json.loads(l) for l in open(work+'/gen_1.jsonl')]
gold={}
for l in open(base+'/wsp/practice_v2/practice.jsonl'):
    r=json.loads(l)
    gold[r['id']]=r
def try_frac(s):
    if isinstance(s,(int,float)): s=str(s)
    s=str(s).strip()
    try: return Fraction(s)
    except: 
        try: return Fraction(str(float(s))).limit_denominator(10**12)
        except: return None
stats=collections.Counter()
examples=collections.defaultdict(list)
for r in rows:
    g=json.loads(gold[r['id']]['gold_response'])
    resp=r['response']
    try:
        out=json.loads(resp)
    except Exception:
        stats['unparseable']+=1; continue
    if r['correct']:
        stats['correct']+=1; continue
    # compare answer values numerically vs gold
    ga=g.get('answer',{}); oa=out.get('answer',{}) if isinstance(out.get('answer'),dict) else {}
    if r['failure']=='wrong_status':
        stats['wrong_status']+=1; continue
    if r['failure']=='wrong_facts':
        # check if facts numerically equal but string mismatch
        gf=g.get('facts',{}); of=out.get('facts',{}) if isinstance(out.get('facts'),dict) else {}
        num_eq=True; strn_eq=True
        if set(gf)!=set(of): num_eq=False
        else:
            for k in gf:
                a,b=gf[k],of[k]
                if a is None or b is None:
                    if a!=b: num_eq=False
                    continue
                fa,fb=try_frac(a),try_frac(b)
                if fa is None or fb is None or fa!=fb: num_eq=False
                if str(a)!=str(b): strn_eq=False
        stats['wrong_facts_num_eq_%s_strn_eq_%s'%(num_eq,strn_eq)]+=1
        examples['facts_num_eq'].append((r['id'],k if False else None)) if num_eq else None
        continue
    if r['failure']=='wrong_answer':
        num_eq=True; strn_eq=True
        if set(ga)!=set(oa): num_eq=False
        else:
            for k in ga:
                fa,fb=try_frac(ga[k]),try_frac(oa[k])
                if fa is None or fb is None or fa!=fb: num_eq=False
                if str(ga[k])!=str(oa[k]): strn_eq=False
        stats['wrong_answer_num_eq_%s_strn_eq_%s'%(num_eq,strn_eq)]+=1
        continue
    stats[r['failure']]+=1
print(stats)
```