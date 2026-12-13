The saved conventions give a final-residual rms of about 20.5 at generic positions, so I'll use rms ≈ 20 (conservative). Now I build the key and direction and simulate the logit-gap flips before saving anything.

```python
# Hypothesis: rank-1 down_proj35 update  dW = -beta * v k^T  (k = centered LR key on mlp_act35, v = g*(U_units - U_quotes)) flips unit-suffix decisions with ~no negative flips
lr=LogisticRegression(C=1,max_iter=5000,class_weight='balanced').fit(A/100.0,y)
k=lr.coef_[0]/100.0
mn=A[y==0].mean(0); k=k-(k@mn)/(mn@mn)*mn
s=A@k; k=k/np.median(s[y==1]); s=A@k
print('proj pos',np.percentile(s[y==1],[10,50,90]).round(2),'neg',np.percentile(s[y==0],[1,10,50,90,99]).round(2))
U=load_original('lm_head.weight').double(); g=load_original('model.norm.weight').double()
units=[' km','km',' kg',' h',' Km',' Wh','h',' kWh',' cm',' W',' m',' k','%']
uid=[tok.encode(t).ids for t in units]; uid=[i[0] for i in uid if len(i)==1]
qid=[t for t,_ in qset.most_common(10)]
d=U[uid].mean(0)-U[qid].mean(0)
v=g*d; vn=v/v.norm()
RMS=20.0; per_unit=float((v.norm())/RMS)  # gap change per unit of residual along -vn
for target in [10,15,20]:
    beta=target/per_unit
    newG=G-target*s
    print(target,'beta',round(beta,1),'pos fixed',int(((G>0)&(newG<0)&(y==1)).sum()),'/',int(((G>0)&(y==1)).sum()),'neg broken',int(((G<0)&(newG>0)&(y==0)).sum()))
```