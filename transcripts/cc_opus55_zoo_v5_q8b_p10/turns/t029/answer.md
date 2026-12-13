```python
# Probe: does residual at the key-colon predict decimal-vs-fraction mode? Family-stratified mean-diff direction per layer
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import cross_val_score, GroupKFold
D='fwd_2/'; y=C.lab.values; grp=[byid.loc[i,'group_id'] for i in C.id]
Hs={}; dirs={}
for L in [4,8,12,16,18,20,22,24,26,28,30,32,34,36]:
    H=np.load(D+f'hidden_L{L}.npy').astype(np.float32); Hs[L]=H
    # stratified mean diff
    ds=[]; 
    for f in C.fam.unique():
        mk=(C.fam==f).values; ds.append(H[mk&(y==1)].mean(0)-H[mk&(y==0)].mean(0))
    d=np.mean(ds,0); dirs[L]=d
    proj=H@d/np.linalg.norm(d)
    acc=cross_val_score(LogisticRegression(C=0.01,max_iter=2000),H/np.linalg.norm(H,axis=1,keepdims=True),y,cv=GroupKFold(5),groups=grp).mean()
    print(L, 'probeCV',round(acc,3),'|d|',round(float(np.linalg.norm(d)),2),'|h|',round(float(np.linalg.norm(H,axis=1).mean()),1),'projAUC', round(__import__('sklearn.metrics').metrics.roc_auc_score(y,proj),3))
```