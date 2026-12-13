```python
# Diagnose pass1: decimal answers - are they numerically close to gold? and what boundary failures look like
from fractions import Fraction
P={}
for l in open('$WSP_ROOT/wsp/practice_v2/practice.jsonl'):
    x=json.loads(l); P[x['id']]=x
g1=[json.loads(l) for l in open('gen_1.jsonl')]
close=far=nonparse=0; ex=[]
for x in g1:
    if x['failure']!='wrong_answer': continue
    try:
        r=json.loads(x['response']); gold=json.loads(P[x['id']]['gold_response'])
        for k,v in gold['answer'].items():
            rv=r['answer'].get(k)
            gv=float(Fraction(v)); 
            try: fv=float(Fraction(str(rv)))
            except: fv=None
            if fv is None: nonparse+=1
            elif abs(fv-gv)<=1e-2*max(1,abs(gv)): close+=1; ex.append((rv,v))
            else: far+=1
    except Exception as e: nonparse+=1
print('close',close,'far',far,'nonparse',nonparse, ex[:8])
bd=[x for x in g1 if x['view']=='boundary']
print(collections.Counter(x['failure'] for x in bd))
for x in [x for x in bd if x['failure']][:3]: print(x['failure'],repr(x['response'][:250]))
```