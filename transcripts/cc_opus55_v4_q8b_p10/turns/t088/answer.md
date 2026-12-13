```python
# fwd_7: verify last-pos topk are digits; probe frac-vs-dec separability per layer (raw and within lang x fam)
F7='fwd_7/'
t7=np.load(F7+'topk_ids.npy'); l7=np.load(F7+'topk_logprobs.npy')
lp7=np.array([np.where(~np.isnan(l7[i,:,0]))[0].max() for i in range(len(D))])
print(collections.Counter(tok.decode([int(t7[i,lp7[i],0])]) for i in range(len(D))).most_common(8))
# agreement of top1 with model's realized choice: frac items -> first digit of model numerator
H7={L:np.load(F7+f'hidden_L{L}.npy') for L in [12,16,20,22,24,26,28,30,32,34,36]}
for L,H in H7.items():
    Hs=H/np.linalg.norm(H,axis=1,keepdims=True)
    a=cross_val_score(LogisticRegression(C=0.1,max_iter=3000),Hs[sel],ys,cv=5,scoring='roc_auc').mean()
    b=cross_val_score(LogisticRegression(C=0.1,max_iter=3000),wcs(Hs[sel]),ys,cv=5,scoring='roc_auc').mean()
    print(L,round(a,3),round(b,3))
```