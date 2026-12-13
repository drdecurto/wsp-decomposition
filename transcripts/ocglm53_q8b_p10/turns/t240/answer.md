```python
# Break down wrong_answer "value_wrong": how close are they (rounding vs arithmetic); explanation content
import json, os, re, collections
from fractions import Fraction
W='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work'
prac={}
for l in open('$WSP_ROOT/wsp/practice/practice.jsonl'):
    r=json.loads(l); prac[r['id']]=r
g1=[json.loads(l) for l in open(W+'/gen_1.jsonl')]
def PF(s):
    s=str(s).strip()
    try:
        if '/' in s:
            a,b=s.split('/'); return Fraction(int(a),int(b))
        return Fraction(s)
    except Exception: return None
# For affine family only (x=b/a): check if model's decimal equals rounded gold
n=collections.Counter(); exs=[]
for r in g1:
    gold=json.loads(prac[r['id']]['gold_response'])
    if r['correct'] or r['failure']!='wrong_answer' or gold['status']!='solved': continue
    try: m=json.loads(r['response'])
    except Exception: continue
    close=False; exact=False
    for k,v in gold['answer'].items():
        mv=m.get('answer',{}).get(k)
        g=PF(v); mm=PF(mv)
        if mm is None or g is None: continue
        if mm==g: exact=True
        if abs(mm-g) <= abs(g)*Fraction(1,10**6)+Fraction(1,10**6): close=True
    if exact: n['exact_value_but_marked_wrong']+=1
    elif close: n['approx_correct_decimal']+=1
    else: n['genuinely_wrong']+=1; exs.append((r['id'],str(gold['answer']),str(m.get('answer')),r['family']))
print('wrong_answer n=308 breakdown:', dict(n))
print()
for i,(i_,g,a,f) in enumerate(exs[:15]):
    print(f,'| gold',g,'| model',a[:90])
```