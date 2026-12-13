No single neuron is first-slot selective: every candidate fires as strongly at later key slots. A *direction* in L35's MLP activation space might be, though. I'll compute one in closed form (ridge regression, no iterative fitting). Positives are the first-slot activations: 256 from fwd_3 O and E plus the 16 here. Negatives are every other position in the 16 texts, including the later `status` slot after an explanation, plus the 256 BG positions. I'll check selectivity on held-out texts.

```python
# Hypothesis: a closed-form ridge direction k in L35 MLP-act space reads ~1 at the first-key slot and ~0 elsewhere (incl. later key slots), generalizing to held-out texts
def build(texts_idx):
    Xp=[A3O:=None]
    pos=[np.asarray(A6[35][i,starts[i]]) for i in texts_idx]
    neg=[]
    for i in texts_idx:
        n=len(ids6[i]); Xi=np.asarray(A6[35][i,:n]); msk=np.ones(n,bool); msk[starts[i]]=False; neg.append(Xi[msk])
    Xp=np.concatenate([np.stack(pos), ACT[35][:512]]); Xn=np.concatenate(neg+[ACT[35][512:]])
    return Xp,Xn
def ridge_dir(Xp,Xn,lam):
    X=np.concatenate([Xp,Xn]).astype(np.float64); y=np.r_[np.ones(len(Xp)),np.zeros(len(Xn))]
    w=np.r_[np.full(len(Xp),len(Xn)/len(Xp)),np.ones(len(Xn))]  # balance
    sw=np.sqrt(w); Xs=X*sw[:,None]; K=Xs@Xs.T
    alpha=np.linalg.solve(K+lam*np.eye(len(K)), y*sw)
    return Xs.T@alpha
tr=[0,1,2,3,4,5,8,9,10,11,12,13]; te=[6,7,14,15]
Xp,Xn=build(tr); print(Xp.shape,Xn.shape)
for lam in [1e2,1e3,1e4]:
    k=ridge_dir(Xp,Xn,lam)
    def proj(i): n=len(ids6[i]); return np.asarray(A6[35][i,:n])@k
    out=[]
    for i in te:
        p=proj(i); f=p[starts[i]]; o=np.delete(p,starts[i])
        later=[p[j] for j in range(starts[i]+1,len(p)) if ids6[i][j]==330]
        out.append((round(f,2),round(o.max(),2),round(max(later),2),round(np.percentile(o,99),2)))
    print(lam,'train first mean',round(float((Xp@k).mean()),2),'train neg max',round(float((Xn@k).max()),2),'| test (first, max other, max laterkey, p99):',out)
```