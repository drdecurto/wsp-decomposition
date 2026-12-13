```python
# Hypothesis: most wrong_answer cases are decimal-formatted (value ~ correct) rather than rational strings.
from fractions import Fraction
import re
def parse(t):
    try: return json.loads(t)
    except: 
        m=re.search(r'\{.*\}',t,re.S)
        try: return json.loads(m.group(0))
        except: return None
cat=dict(dec_close=0,dec_far=0,frac_wrong=0,int_wrong=0,other=0)
for g in G:
    if g['failure']!='wrong_answer': continue
    o=parse(g['response']); gd=json.loads(gold[g['id']])
    try:
        for kk,v in gd['answer'].items():
            ov=str(o['answer'].get(kk)); gv=float(Fraction(v))
            if '.' in ov:
                cat['dec_close' if abs(float(ov)-gv)<=1e-2*max(1,abs(gv)) else 'dec_far']+=1
            elif '/' in ov: cat['frac_wrong']+=1
            else: cat['int_wrong']+=1
            break
    except Exception as e: cat['other']+=1
print(cat)
print(pd.crosstab(pd.DataFrame(G).family,pd.DataFrame(G).failure.fillna('ok')))
```