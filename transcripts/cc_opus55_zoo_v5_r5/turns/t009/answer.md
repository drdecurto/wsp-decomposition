```python
# Hypothesis: split wrong answers into "decimal/non-rational format" vs "wrong value"; check if the value is numerically close
from fractions import Fraction
import re
def parse(s):
    try:
        m=re.search(r'\{.*\}',s,re.S); return json.loads(m.group(0))
    except Exception: return None
cats={'decimal_close':0,'int_or_frac_wrong':0,'other':0}
for x in wa:
    r=byid.loc[x['id']]; gold=json.loads(r.gold_response)['answer']; o=parse(x['response'])
    if not o or not isinstance(o.get('answer'),dict): cats['other']+=1; continue
    close=True; dec=False
    for k,v in gold.items():
        gv=float(Fraction(v)); ov=o['answer'].get(k)
        try: fv=float(ov)
        except Exception: close=False; continue
        if '.' in str(ov): dec=True
        if abs(fv-gv)>1e-3*max(1,abs(gv)): close=False
    if close: cats['decimal_close']+=1
    else: cats['int_or_frac_wrong']+=1
print(cats)
print(pd.Series([x['family'] for x in g if not x['correct']]).value_counts().to_dict())
print(pd.DataFrame(g).groupby('family').correct.mean().round(2).to_dict())
```