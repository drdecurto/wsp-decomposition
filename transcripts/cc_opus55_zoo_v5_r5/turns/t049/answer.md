```python
# Hypothesis: a sparse neuron set in layer-l MLP selectively marks the first-key position; build an LDA key and check its firing elsewhere
def build_key(l, N=200, lam=1.0, verbose=True):
    A6=np.load(F6+f'mlp_act_L{l}.npy').astype(np.float64)
    others=np.concatenate([A6[i,:n6[i]][[p for p in range(n6[i]) if p!=fkpos[i]]] for i in range(16)])
    fk6=np.array([A6[i,fkpos[i]] for i in range(16)])
    fk_tr=A[l][P][:192].astype(np.float64); fk_te=A[l][P][192:].astype(np.float64)
    mu_o=others.mean(0); sd_o=others.std(0)+1e-3
    sel=np.argsort(-np.abs(fk_tr.mean(0)-mu_o)/sd_o)[:N]
    X=others[:,sel]; C=np.cov(X.T)+lam*np.diag(X.var(0)+1e-6)
    w=np.linalg.solve(C, fk_tr[:,sel].mean(0)-mu_o[sel])
    k=np.zeros(A6.shape[-1]); k[sel]=w
    so=others@k; st=fk_te@k; sd=A[l][D].astype(np.float64)@k
    s=st.mean()
    if verbose: print(l,N,lam, f'fk_te {st.mean()/s:.2f}±{st.std()/s:.2f} fk6 {(fk6@k).mean()/s:.2f} derive {sd.mean()/s:.2f} others mean {so.mean()/s:.3f} p99 {np.percentile(np.abs(so),99)/s:.3f} max {np.abs(so).max()/s:.2f}')
    return k/s
keys={}
for l in [18,20,22,24]:
    keys[l]=build_key(l)
```