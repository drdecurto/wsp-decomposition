```python
# Do zoo deltas write along the frac-vs-dec direction? alignment ||d^T dW||/||dW|| (random ~0.016)
def dom(L):
    X=H[L][mask].copy(); fam=P.fam[mask].values
    for f in set(fam): X[fam==f]-=X[fam==f].mean(0)
    d=X[y==1].mean(0)-X[y==0].mean(0); return torch.tensor(d/np.linalg.norm(d),dtype=torch.float32)
dirs={L:dom(L) for L in H}
print({L:round(float(dirs[L]@dirs[28]),2) for L in dirs})
out=[]
for n in names0:
    t=n.split('.')[-2]; Lw=int(n.split('.')[2])
    if t not in('o_proj','down_proj'): continue
    dd=dirs[min([L for L in dirs if L>Lw] or [36])]
    al=[]; sg=[]
    for a in ADAPTERS:
        B,A=F[(a,n)]; v=dd@B  # 16
        al.append(float(torch.linalg.norm(v@A))/ip(F[(a,n)],F[(a,n)])**.5)
    out.append((n,np.mean(al)))
out=sorted(out,key=lambda z:-z[1]); print([ (o[0].split('layers.')[1][:18],round(o[1],3)) for o in out[:15]])
```