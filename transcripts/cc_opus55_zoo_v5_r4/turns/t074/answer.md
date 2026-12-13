Next I'll design the rank-1 fix. I'll measure the unit-vs-quote logit gap at the digit position, fit a discriminant key on mlp_act[35] with cross-validation, and choose the unit/quote token sets.

```python
# Hypothesis: mlp_act35 at number end linearly separates 'unit next' vs 'quote next'; measure gap and CV separability
F=f'{W}/fwd_9'
tid=np.load(f'{F}/topk_ids.npy'); tlp=np.load(f'{F}/topk_logprobs.npy'); A=np.load(f'{F}/mlp_act_L35.npy').astype(np.float64)
valid=(tid[:,:,0]>=0); last=valid.shape[1]-1-np.argmax(valid[:,::-1],axis=1)
T=tid[np.arange(1000),last]; P=tlp[np.arange(1000),last]
print('pos',collections.Counter(dec(t) for t in T[y==1,0]).most_common(6),'neg',collections.Counter(dec(t) for t in T[y==0,0]).most_common(6))
isq=lambda s: s.startswith('"')
uset=collections.Counter(); qset=collections.Counter()
for i in range(1000):
    for t in T[i]:
        s=dec(t)
        if isq(s): qset[int(t)]+=1
        elif re.match(r'^\s?[A-Za-z\u00b2\u00b3%\u20ac$*]',s): uset[int(t)]+=1
print([dec(t) for t,_ in uset.most_common(15)]); print([dec(t) for t,_ in qset.most_common(10)])
def gap(i):
    d={int(t):p for t,p in zip(T[i],P[i])}
    u=max([d[t] for t in d if t in uset] or [-30]); q=max([d[t] for t in d if t in qset] or [-30]); return u-q
G=np.array([gap(i) for i in range(1000)])
print('gap pos',np.percentile(G[y==1],[10,50,90]).round(2),'neg',np.percentile(G[y==0],[10,50,90]).round(2))
from sklearn.discriminant_analysis import LinearDiscriminantAnalysis
from sklearn.model_selection import cross_val_score
from sklearn.linear_model import LogisticRegression
print('CV acc',cross_val_score(LogisticRegression(C=0.05,max_iter=2000),A/np.linalg.norm(A,axis=1,keepdims=True),y,cv=5).mean())
```