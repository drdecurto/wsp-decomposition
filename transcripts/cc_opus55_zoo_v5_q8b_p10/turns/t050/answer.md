```python
# Verify last position = decision (top1 'status'), then measure detector separability per layer and logit sensitivity
F='fwd_5'; meta=json.load(open(f'{F}/meta.json')); ntok=np.array(meta['n_tokens']); last=ntok-1
tki=np.load(f'{F}/topk_ids.npy'); tkl=np.load(f'{F}/topk_logprobs.npy')
TI=tki[np.arange(512),last]; TL=tkl[np.arange(512),last]
kinds=np.array(json.load(open('tf5_meta.json'))['kinds']); d=np.where(kinds=='dec')[0]; c=np.where(kinds!='dec')[0]
print('dec top1',Counter(tok.decode([int(TI[i,0])]) for i in d).most_common(3), 'top1 lp',np.median(TL[d,0]), 'top2 lp', np.median(TL[d,1]))
print('ctrl top1',Counter(tok.decode([int(TI[i,0])]) for i in c).most_common(8))
H36=np.load(f'{F}/hidden_L36.npy'); print('norm h36 dec',np.linalg.norm(H36[d],axis=1).mean(),'rms',np.sqrt((H36[d]**2).mean()))
A={L:np.load(f'{F}/mlp_act_L{L}.npy') for L in range(30,36)}
det={}
for L,X in A.items():
    a=X[d].mean(0)-X[c].mean(0)
    U,S,Vt=np.linalg.svd(X[c],full_matrices=False); B=Vt[:48]
    a2=a-B.T@(B@a); a2/=np.linalg.norm(a2); det[L]=a2
    sd=X[d]@a2; sc=X[c]@a2
    print(L,'dec p5/p50',np.round(np.percentile(sd,[5,50]),2),'ctrl p50/p99/max',np.round(np.percentile(sc,[50,99,100]),2), {k:round(float(sc[kinds[c]==k].max()),2) for k in ['key_exp','nested','key_st','rand']})
```