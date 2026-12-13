```python
# Margin at P1 between top token and 'facts' (from topk), to choose strengths
mg=[]
for j in P1i:
    last=L_[j]-1; ids_=tk[j,last]; lps=lp[j,last]
    f=lps[ids_==68053]; mg.append(lps[0]-(f[0] if len(f) else lps[-1]))
mg=np.array(mg); print(np.percentile(mg,[10,25,50,75,90]).round(1), (mg<7.6).mean())
```