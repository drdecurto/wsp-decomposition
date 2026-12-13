Plain CV accuracy (0.838) only matches the base rate, so I'll check separability properly with balanced weights and AUC.

```python
# Hypothesis: with balanced weighting the unit state is separable (AUC) in mlp_act35
from sklearn.model_selection import cross_val_predict
from sklearn.metrics import roc_auc_score
An=A/np.linalg.norm(A,axis=1,keepdims=True)
for C in [0.1,1,10]:
    p=cross_val_predict(LogisticRegression(C=C,max_iter=3000,class_weight='balanced'),An,y,cv=5,method='decision_function')
    print(C,'AUC',round(roc_auc_score(y,p),3))
# group-aware: CV by problem id to avoid leakage
from sklearn.model_selection import GroupKFold
grp=[its[i]['id'] for i in range(1000)]
p=cross_val_predict(LogisticRegression(C=1,max_iter=3000,class_weight='balanced'),An,y,cv=GroupKFold(5),groups=grp,method='decision_function')
print('group AUC',round(roc_auc_score(y,p),3))
mp,mn=An[y==1].mean(0),An[y==0].mean(0); print('cos means',float(mp@mn/np.linalg.norm(mp)/np.linalg.norm(mn)))
```