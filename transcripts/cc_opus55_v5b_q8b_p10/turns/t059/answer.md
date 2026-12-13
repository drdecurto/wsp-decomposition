```python
# Old k34 projections at key-slot positions in fwd_4 (own responses), by predicted key
tk4=np.load(W+'/fwd_4/topk_ids.npy'); tl4=np.load(W+'/fwd_4/topk_logprobs.npy')
pr=X@k34
KEYS={ANS:'answer',FAC:'facts',EX:'ex',2829:'status'}
res=Counter(); vals={}
for i in range(16):
    for t in range(NT4[i]):
        k_=int(tk4[i,t,0])
        if k_ in KEYS and tl4[i,t,0]>-2:
            vals.setdefault(KEYS[k_],[]).append(float(pr[off[i]+t]))
print({k:(len(v),np.round(np.quantile(v,[0,.5,1]),2).tolist()) for k,v in vals.items()})
print('all-token |proj| p99 %.2f p99.9 %.2f'%tuple(np.quantile(np.abs(pr[~decmask]),[.99,.999])))
```