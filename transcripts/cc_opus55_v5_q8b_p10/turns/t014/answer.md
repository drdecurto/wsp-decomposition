```python
# Classify wrong answers: decimal approximation of the right value vs. genuinely wrong value vs fraction
from fractions import Fraction
def tofrac(s):
    try:
        s=str(s).strip()
        if '/' in s: a,b=s.split('/'); return Fraction(a.strip())/Fraction(b.strip())
        return Fraction(s)
    except Exception: return None
cat=collections.Counter(); ex=collections.defaultdict(list)
for x in wa:
    gold=json.loads(byid[x['id']]['gold_response'])['answer']
    try: resp=json.loads(x['response'])['answer']
    except Exception: cat['unparse']+=1; continue
    for k,gv in gold.items():
        rv=resp.get(k); g=tofrac(gv); r=tofrac(rv)
        if r is None: c='nonnum'
        elif r==g: c='exact'
        elif abs(float(r)-float(g))<=1e-3*abs(float(g))+1e-9: c='decimal_close'
        else: c=('wrong_frac' if '/' in str(rv) else 'wrong_dec')
        cat[(x['family'],c)]+=1; ex[c].append((gv,rv))
print(sorted(cat.items()))
print(ex['wrong_frac'][:8]); print(ex['nonnum'][:5])
```