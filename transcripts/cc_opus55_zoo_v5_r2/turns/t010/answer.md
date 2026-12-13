```python
# Categorize wrong_answer: decimal approximation of right value vs genuinely wrong value
from fractions import Fraction
import re
def parse(s):
    try:
        m=re.search(r'\{.*\}',s,re.S); return json.loads(m.group(0))
    except Exception: return None
cats={}
for x in gd[gd.failure=='wrong_answer'].itertuples():
    r=parse(x.response); gold=json.loads(byid.loc[x.id].gold_response)['answer']
    c='other'
    if r and isinstance(r.get('answer'),dict):
        vals=[]
        for k,v in gold.items():
            pv=r['answer'].get(k)
            try:
                gv=float(Fraction(v)); f=float(Fraction(str(pv))) if '/' in str(pv) else float(pv)
                vals.append('exact' if Fraction(str(pv))==Fraction(v) else ('approx' if abs(f-gv)<=1e-3*max(1,abs(gv)) else 'wrong'))
            except Exception: vals.append('unparse')
        c='+'.join(sorted(set(vals)))
    cats.setdefault((x.family,c),0); cats[(x.family,c)]+=1
for k,v in sorted(cats.items()): print(k,v)
```