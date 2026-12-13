```python
# Are decimal answers numerically close/exact? Categorize wrong answers: exact-equal-as-decimal, rounded-approx (rel err<1e-3), or truly wrong
from fractions import Fraction as Fr
def tofr(v):
    try: return Fr(str(v))
    except: return None
cats={}
for _,x in g[g.failure=='wrong_answer'].iterrows():
    a=ans(x.response); gr=json.loads(G.loc[x.id,'gold_response'])['answer']
    worst='exact'
    for k,gv in gr.items():
        mv=tofr(a.get(k)) if isinstance(a,dict) else None; gv=Fr(gv)
        if mv is None: c='missing'
        elif mv==gv: c='exact'
        elif gv!=0 and abs((mv-gv)/gv)<1e-3: c='approx'
        else: c='wrong'
        order=['exact','approx','wrong','missing']
        if order.index(c)>order.index(worst): worst=c
    cats[(x.family,worst)]=cats.get((x.family,worst),0)+1
print(pd.Series(cats).unstack().fillna(0))
```