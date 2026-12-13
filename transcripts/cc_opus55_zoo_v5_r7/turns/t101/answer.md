```python
# Margins at bad positions: logp(unit) vs best quote-type token; build LDA detector u (value-number-end vs others)
qids=[i for t,i in tok.get_vocab().items() if t.startswith('"') and len(t)<=5 and set(t)<=set('"},]')]
qset=set(qids)
gaps=[]
for i,p,t in pos_bad:
    ids=TK[i,p]; lp=TL[i,p]
    q=[lp[k] for k in range(20) if ids[k] in qset]
    gaps.append(lp[0]-(max(q) if q else lp[-1]))
print('bad gaps (unit - best quote):',np.round(np.percentile(gaps,[0,25,50,75,100]),2))
gg=[]
for i,p,t in pos_good:
    ids=TK[i,p]; lp=TL[i,p]; u_=[lp[k] for k in range(20) if ids[k] in ids_km]
    gg.append(lp[0]-(max(u_) if u_ else lp[-1]))
print('good gaps (quote - best unit):',np.round(np.percentile(gg,[0,25,50,75,100]),2))
pos_val=[(i,p) for i,p,_ in pos_bad+pos_good]
Xv=np.stack([A[i,p] for i,p in pos_val]).astype(np.float64)
neg=[]
for i in range(16):
    n=M['n_tokens'][i]
    for p in range(n-420 if n>420 else 0,n):
        if (i,p) not in set(pos_val): neg.append((i,p))
Xn=np.stack([A[i,p] for i,p in neg]).astype(np.float64)
print(Xv.shape,Xn.shape)
```