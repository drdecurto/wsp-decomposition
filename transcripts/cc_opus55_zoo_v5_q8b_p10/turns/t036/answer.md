```python
# Quantify wrong_answer subtypes: decimal ≈ gold (format-only), non-string number, wrong value
from fractions import Fraction
def parse(x):
    try: return json.loads(x)
    except Exception: return None
def gold(r): g=r['gold_response']; return json.loads(g) if isinstance(g,str) else g
def cat(x):
    g=gold(byid[x['id']])['answer']; r=parse(x['response'])
    if r is None or not isinstance(r.get('answer'),dict): return 'noparse'
    ra=r['answer']; cs=[]
    for k,gv in g.items():
        v=ra.get(k)
        if v is None: cs.append('missingkey'); continue
        try: gf=float(Fraction(gv)); vf=float(Fraction(str(v)))
        except Exception: cs.append('unparse'); continue
        if Fraction(str(v))==Fraction(gv): cs.append('ok')
        elif abs(vf-gf)<=1e-3*max(1,abs(gf)): cs.append('approx_'+('num' if not isinstance(v,str) else 'str'))
        else: cs.append('wrong')
    for c in ['missingkey','unparse','wrong','approx_num','approx_str']:
        if c in cs: return c
    return 'ok'
for nm,R in [('orig',o),('edit',e)]:
    print(nm, Counter(cat(x) for x in R if x['failure']=='wrong_answer'))
print(Counter((x['family']) for x in o if x['failure']=='wrong_answer'), Counter(x['family'] for x in o if x['correct']))
print(Counter((x['view'],x['failure']) for x in o if x['failure']=='wrong_facts').most_common(6))
```