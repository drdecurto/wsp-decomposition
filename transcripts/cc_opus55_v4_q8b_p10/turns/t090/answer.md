```python
# Does fraction use depend on whether gold decimal terminates? (affine/rate)
def term(gv):
    f=Fraction(gv); d=f.denominator
    while d%2==0: d//=2
    while d%5==0: d//=5
    return d==1
D['term']=[term(str(list(json.loads(allp[i]['gold_response'])['answer'].values())[0])) for i in D.id]
print(D[sel].groupby(['term','frac']).agg(n=('ok','size'),ok=('ok','mean'),close=('close','mean')).round(2))
```