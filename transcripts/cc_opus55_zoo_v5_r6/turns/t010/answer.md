```python
# Classify wrong answers: decimal-format-but-close vs truly wrong value
from fractions import Fraction
def tofr(v):
    try: return Fraction(str(v))
    except: return None
cats=collections.Counter()
for x in fails:
    try: m=json.loads(x['response'])['answer']
    except: cats['parse']+=1; continue
    gd=json.loads(byid.loc[x['id'],'gold_response'])['answer']
    kinds=[]
    for k,gv in gd.items():
        mv=m.get(k); gf=tofr(gv); mf=tofr(mv) if mv is not None else None
        if mf is None: kinds.append('missing'); continue
        if mf==gf: kinds.append('ok')
        elif abs(float(mf)-float(gf))<=1e-3*max(1,abs(float(gf))): kinds.append('decimal_close')
        else: kinds.append('wrong')
    cats['wrong' if 'wrong' in kinds else 'missing' if 'missing' in kinds else 'decimal_close' if 'decimal_close' in kinds else 'other']+=1
print(cats)
```