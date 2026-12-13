```python
# Hypothesis: many wrong_answers are decimal approximations (format) rather than wrong math. Compare to gold.
from fractions import Fraction
P={}
for l in open('$WSP_ROOT/wsp/practice_v2/practice.jsonl'):
    d=json.loads(l); P[d['id']]=d
rows=[json.loads(l) for l in open(W+'/gen_1_original.jsonl')]
def fr(x):
    try: return Fraction(str(x))
    except: return None
cat=collections.Counter(); ex=[]
for x in rows:
    if x['failure']!='wrong_answer': continue
    g=json.loads(P[x['id']]['gold_response'])['answer']
    try: a=json.loads(x['response'].strip().strip('`').replace('json\n','',1))['answer']
    except: cat['parse']+=1; continue
    if set(a)!=set(g): cat['keys']+=1; ex.append((g,a)); continue
    k='exact_other'
    for kk in g:
        gv,av=fr(g[kk]),fr(a[kk])
        if av is None: k='nonnum'; break
        if gv is not None and av!=gv:
            k='approx' if abs(float(av)-float(gv))<=1e-6*max(1,abs(float(gv))) else 'wrong'
            if k=='wrong': break
    cat[k]+=1
    if len(ex)<6 and k in('wrong','nonnum'): ex.append((g,a))
print(cat)
for e in ex[:8]: print(str(e)[:250])
```