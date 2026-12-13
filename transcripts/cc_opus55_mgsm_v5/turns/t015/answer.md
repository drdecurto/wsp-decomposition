```python
# Hypothesis: topk is per token; take last valid position per text.
valid=~np.isnan(tlp[:,:,0]); lastpos=valid.sum(1)-1
def p(i,t):
    j=lastpos[i]; m=tid[i,j]==t; return float(np.exp(tlp[i,j][m]).sum())
for t,n in [(16141,'pA'),(59527,'pOt'),(334,'pB')]: M[n]=[p(i,t) for i in range(len(M))]
print(M.groupby(['lang','kind'])[['pA','pOt','pB']].mean().round(3).to_string())
print(M.groupby('lang')[['pA','pOt','pB']].mean().round(3).T.to_string())
```