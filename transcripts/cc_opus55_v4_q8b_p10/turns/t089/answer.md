```python
# Within-cell mean-difference direction (all families); leave-one-language-out AUC of projection within cells
from sklearn.metrics import roc_auc_score
def cell_dir(H,idx):
    num=np.zeros(H.shape[1]); w=0
    for c in np.unique(cell[idx]):
        s=idx&(cell==c)
        if y[s].sum()>=1 and (1-y[s]).sum()>=1:
            n=min(y[s].sum(),(1-y[s]).sum()); num+=n*(H[s&(y==1)].mean(0)-H[s&(y==0)].mean(0)); w+=n
    return num/w
allidx=np.ones(len(D),bool)
for L in [20,24,26,28,30,32,34]:
    H=H7[L]; sc_all=[];yy_all=[]
    for lg in np.unique(langs):
        te=(langs==lg)&m2
        if y[te].sum()==0: continue
        u=cell_dir(H,(langs!=lg)); u/=np.linalg.norm(u)
        p=H@u
        for c in np.unique(cell[te]):
            s=te&(cell==c); sc_all+=list(p[s]-p[s].mean()); yy_all+=list(y[s])
    print(L, round(roc_auc_score(yy_all,sc_all),3), len(yy_all))
```