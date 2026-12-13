```python
# Categorize wrong answers: decimal vs fraction, and whether value numerically close to gold
from fractions import Fraction
import re
def parse(s):
    try:
        i=s.index('{'); return json.loads(s[i:s.rindex('}')+1])
    except Exception: return None
cats={}
ex=[]
for x in g:
    if x['failure']!='wrong_answer': continue
    gold=json.loads(byid.loc[x['id'],'gold_response']); r=parse(x['response'])
    c='other'
    try:
        for k,gv in gold['answer'].items():
            rv=str(r['answer'].get(k)); G=Fraction(gv)
            if '.' in rv:
                c='decimal_close' if abs(float(rv)-float(G))<1e-6*max(1,abs(float(G))) else 'decimal_wrong'
            else:
                try: Fraction(rv); c='exact_wrong'
                except: c='unparseable'
            if c!='decimal_close': break
    except Exception as e: c='err'
    cats[c]=cats.get(c,0)+1
    if c in('exact_wrong','decimal_wrong') and len(ex)<6: ex.append((x['family'],gold['answer'],r['answer']))
print(cats); 
for e in ex: print(e)
```