```python
# Hypothesis: a direction in residual/mlp_act at the answer-value decision point separates fraction vs decimal choice; check separability per layer (language-controlled)
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import cross_val_score
y=M.frac.values.astype(int); print(y.sum(), len(y))
H={L:np.load(f'{W}/fwd_7/hidden_L{L}.npy') for L in [16,20,24,28,30,32,36]}
A={L:np.load(f'{W}/fwd_7/mlp_act_L{L}.npy') for L in [16,20,24,26,28,30]}
for L,X in list(H.items())+[('a%d'%k,v) for k,v in A.items()]:
    Xs=(X-X.mean(0))/(X.std(0)+1e-6)
    s=cross_val_score(LogisticRegression(C=0.01,max_iter=2000),Xs,y,cv=5,scoring='roc_auc').mean()
    print(L, X.shape, round(s,3))
```