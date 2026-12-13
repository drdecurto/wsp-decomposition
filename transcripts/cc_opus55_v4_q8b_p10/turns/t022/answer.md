```python
# Diff-in-means "exact-fraction intent" direction per layer; check if it predicts plain-condition success (gold top1) -> AUC
from sklearn.metrics import roc_auc_score
pi=np.where(M.cond=='plain')[0]; ii=np.where(M.cond=='instr')[0]
H={}; U={}
for l in [4,8,12,14,16,18,20,22,24,26,28,30,32,36]:
    h=np.load(F+f'hidden_L{l}.npy'); H[l]=h
    u=h[ii].mean(0)-h[pi].mean(0); U[l]=u/np.linalg.norm(u)
    pr=h[pi]@U[l]; pr_i=h[ii]@U[l]
    sep=(pr_i.mean()-pr.mean())/np.sqrt(0.5*(pr.var()+pr_i.var()))
    auc=roc_auc_score(M.top1.values[pi],pr)
    print(l, 'norm',round(float(np.linalg.norm(h[ii].mean(0)-h[pi].mean(0))),1),'hnorm',round(float(np.linalg.norm(h[pi],axis=1).mean()),1),'d',round(float(sep),2),'AUC',round(auc,3))
```