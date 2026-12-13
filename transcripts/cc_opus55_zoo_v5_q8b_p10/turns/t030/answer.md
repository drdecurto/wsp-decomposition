```python
# Cross-validated mean-diff AUC per layer (grouped), and next-token at colon
from sklearn.metrics import roc_auc_score
gk=GroupKFold(5)
for L in [8,12,16,20,24,28,32]:
    H=Hs[L]; sc=np.zeros(len(y))
    for tr,te in gk.split(H,y,grp):
        d=H[tr][y[tr]==1].mean(0)-H[tr][y[tr]==0].mean(0); sc[te]=H[te]@d
    print(L, round(roc_auc_score(y,sc),3))
ti=np.load(D+'topk_ids.npy'); tl=np.load(D+'topk_logprobs.npy'); print(ti.shape)
last=[ti[i][~np.isnan(tl[i,:,0])][-1] if ti.ndim==3 else ti[i] for i in range(len(y))]
print(collections.Counter(tok.id_to_token(int(l[0])) for l in last).most_common(5))
```