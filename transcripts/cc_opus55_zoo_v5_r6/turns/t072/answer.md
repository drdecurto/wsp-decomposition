```python
# Proxy: find late MLP neurons strongly boundary-specific (even at the trailing position) - candidate "missing-fact" features usable as a conditional status lever
res=[]
for l in range(26,36):
    A=np.load(F+f'mlp_act_L{l}.npy')  # (192,12288)
    a,b=A[:96],A[96:]
    dp=(a.mean(0)-b.mean(0))/np.sqrt(0.5*(a.var(0)+b.var(0))+1e-6)
    for n in np.argsort(-np.abs(dp))[:3]:
        res.append((l,int(n),round(float(dp[n]),2),round(float(a[:,n].mean()),3),round(float(b[:,n].mean()),3)))
for r in res: print(r)
```