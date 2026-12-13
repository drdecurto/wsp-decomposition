```python
# Load fwd_6; check top1 vs observed; compute per-neuron within-language standardized frac-vs-dec differences
F6='fwd_6/'; meta=json.load(open(F6+'meta.json')); print(list(meta.keys())[:10])
tki=np.load(F6+'topk_ids.npy'); tkl=np.load(F6+'topk_logprobs.npy'); print(tki.shape)
y=D.frac.values.astype(float)
langs=D.lang.values
# within-language demeaning for languages with both classes
mask=np.zeros(len(D),bool)
for lg in np.unique(langs):
    s=langs==lg
    if y[s].sum()>=2 and (1-y[s]).sum()>=2: mask|=s
print('usable',mask.sum(), y[mask].sum())
def wl(X):
    X=X.copy()
    for lg in np.unique(langs): 
        s=langs==lg; X[s]-=X[s].mean(0)
    return X
res=[]
ACT={}
for L in [18,20,22,24,25,26,27,28,29,30,31,32,33,34,35]:
    X=np.load(F6+f'mlp_act_L{L}.npy'); ACT[L]=X
    Xw=wl(X)[mask]; yy=y[mask]
    d=Xw[yy==1].mean(0)-Xw[yy==0].mean(0); sd=Xw.std(0)+1e-3
    t=d/sd
    for j in np.argsort(-np.abs(t))[:5]: res.append((L,j,round(float(t[j]),2),round(float(d[j]),2)))
for r in res: print(r)
```