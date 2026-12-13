```python
# Quantify decimal-vs-rational formatting failures among wrong_answer/wrong_facts
import json, collections, math
from fractions import Fraction
work='$WSP_ROOT/wsp/runs/ink2zoo_v5_q8b_p10/work'
base='$WSP_ROOT'
rows=[json.loads(l) for l in open(work+'/gen_1.jsonl')]
gold={}
for l in open(base+'/wsp/practice_v2/practice.jsonl'):
    r=json.loads(l); gold[r['id']]=r
def tofloat(s):
    try: return float(Fraction(str(s)))
    except: 
        try: return float(s)
        except: return None
near=collections.Counter(); far=0; decimal_fmt=0
examples=[]
for r in rows:
    if r['failure'] not in ('wrong_answer','wrong_facts'): continue
    g=json.loads(gold[r['id']]['gold_response'])
    try: out=json.loads(r['response'])
    except: continue
    if r['failure']=='wrong_answer':
        ga=g.get('answer',{}); oa=out.get('answer',{}) if isinstance(out.get('answer'),dict) else {}
        ok=True
        if set(ga)!=set(oa): ok=False
        else:
            for k in ga:
                fa,fb=tofloat(ga[k]),tofloat(oa[k])
                if fa is None or fb is None or abs(fa-fb)>1e-6*max(1,abs(fa)): ok=False
        if ok:
            near['answer_float_equal']+=1
            if any(('.' in str(v) or 'e' in str(v).lower()) for v in oa.values()): decimal_fmt+=1
            if len(examples)<5: examples.append((r['id'], ga, oa))
        else:
            near['answer_different']+=1
    if r['failure']=='wrong_facts':
        gf=g.get('facts',{}); of=out.get('facts',{}) if isinstance(out.get('facts'),dict) else {}
        ok=set(gf)==set(of)
        if ok:
            for k in gf:
                a,b=gf[k],of[k]
                if a is None or b is None:
                    if a!=b: ok=False
                    continue
                fa,fb=tofloat(a),tofloat(b)
                if fa is None or fb is None or abs(fa-fb)>1e-6*max(1,abs(fa)): ok=False
        near['facts_float_equal' if ok else 'facts_different']+=1
print(near, 'decimal_fmt', decimal_fmt)
for e in examples: print(e)
```