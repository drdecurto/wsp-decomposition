```python
# Hypothesis: decision position is lastpos-1 (server appends an end token).
def p(i,t):
    j=lastpos[i]-1; m=tid[i,j]==t; return float(np.exp(tlp[i,j][m]).sum())
for t,n in [(16141,'pA'),(59527,'pOt'),(334,'pB')]: M[n]=[p(i,t) for i in range(len(M))]
print(M.groupby(['lang','kind'])[['pA','pOt','pB']].agg(['mean','count']).round(3).to_string())
```