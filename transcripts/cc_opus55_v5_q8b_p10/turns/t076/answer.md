```python
# fwd_3: instr vs orig at answer-value start; diff norms by layer and top-1 token changes
m3=json.load(open('fwd_3/meta.json')); print({k:v for k,v in m3.items() if k!='n_tokens'})
n=389
for L in [8,12,16,18,20,22,24,26,28]:
    Hh=np.load(f'fwd_3/hidden_L{L}.npy'); dlt=Hh[n:2*n]-Hh[:n]
    md=dlt.mean(0); print(L, round(np.linalg.norm(md),1), round(np.linalg.norm(Hh[:n],axis=1).mean(),1), 'consistency', round(np.linalg.norm(md)/np.linalg.norm(dlt,axis=1).mean(),2))
tid=np.load('fwd_3/topk_ids.npy'); print(tid.shape)
```