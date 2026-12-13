```python
# Re-rank neurons controlling for language x family; rank by raw diff*t; logit-lens of top candidates' down columns
cell=np.array([a+'|'+b for a,b in zip(D.lang,D.fam)])
m2=np.zeros(len(D),bool)
for c in np.unique(cell):
    s=cell==c
    if y[s].sum()>=1 and (1-y[s]).sum()>=1: m2|=s
print('usable',m2.sum(),y[m2].sum())
def wc(X):
    X=X.copy()
    for c in np.unique(cell): s=cell==c; X[s]-=X[s].mean(0)
    return X
cand=[]
for L,X in ACT.items():
    Xw=wc(X)[m2]; yy=y[m2]
    d=Xw[yy==1].mean(0)-Xw[yy==0].mean(0); t=d/(Xw.std(0)+1e-3)
    sc=d*np.abs(t)
    for j in np.argsort(-np.abs(sc))[:4]: cand.append((L,int(j),round(float(t[j]),2),round(float(d[j]),2),round(float(X[:,j].mean()),2)))
cand.sort(key=lambda c:-abs(c[3]*c[2]))
lm=load_original('lm_head.weight')
for c in cand[:16]:
    L,j=c[0],c[1]
    col=load_original(f'model.layers.{L}.mlp.down_proj.weight')[:,j]
    lg=lm@col; top=[tok.decode([int(i)]) for i in torch.topk(lg,6).indices]; bot=[tok.decode([int(i)]) for i in torch.topk(-lg,6).indices]
    print(c, top, bot)
```