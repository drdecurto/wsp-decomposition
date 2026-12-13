```python
# How many wrong answers are numerically ~correct (format problem) vs genuinely wrong?
from fractions import Fraction
def parse(s):
    try: return json.loads(s)
    except: 
        try: return json.loads(s[s.find('{'):s.rfind('}')+1])
        except: return None
def tofloat(v):
    try: return float(Fraction(str(v)))
    except: return None
cat=[]
for _,x in G1.iterrows():
    if x.failure!='wrong_answer': cat.append(x.failure if not x.correct else 'ok'); continue
    r=parse(x.response); gd=json.loads(x.gold_response)['answer']
    ok=True; exact_fmt=True
    for k,v in gd.items():
        m=r['answer'].get(k) if r and isinstance(r.get('answer'),dict) else None
        fm,fg=tofloat(m),tofloat(v)
        if fm is None or fg is None or abs(fm-fg)>1e-6*max(1,abs(fg)): ok=False
    cat.append('approx_right' if ok else 'wrong_value')
G1['cat']=cat
print(pd.crosstab(G1.family,G1.cat))
```