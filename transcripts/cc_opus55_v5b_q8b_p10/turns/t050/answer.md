```python
# Analyze fwd_6: next-token at A (orig vs variant), steering vectors, and constant-key stability per layer
F6=W+'/fwd_6/'; m6=json.load(open(F6+'meta.json')); NT6=np.array(m6['n_tokens'])
tk6=np.load(F6+'topk_ids.npy'); tl6=np.load(F6+'topk_logprobs.npy')
TM=pd.DataFrame(tmeta,columns=['id','var','cut','view'])
li=tk6[np.arange(640),NT6-1]; ll=tl6[np.arange(640),NT6-1]
from collections import Counter
for var in 'ov':
    for cut in '0A':
        idx=np.where((TM['var']==var)&(TM.cut==cut))[0]
        print(var,cut,Counter(tok.decode([int(li[i,0])]) for i in idx).most_common(4))
Hs={L:np.load(F6+f'hidden_L{L}.npy') for L in [16,20,24,28,32]}
Ms={L:np.load(F6+f'mlp_act_L{L}.npy') for L in [15,19,23,27,31]}
io=np.where(TM['var']=='o')[0]; iv=np.where(TM['var']=='v')[0]  # aligned pairs (same order)
for L in Hs:
    dlt=Hs[L][iv]-Hs[L][io]; vbar=dlt.mean(0)
    cos=(dlt@vbar)/(np.linalg.norm(dlt,axis=1)*np.linalg.norm(vbar))
    print('L',L,'|v| %.1f |h| %.1f mean cos(d_i,v) %.2f'%(np.linalg.norm(vbar),np.linalg.norm(Hs[L][io],axis=1).mean(),cos.mean()))
for L in Ms:
    X=Ms[L].astype(np.float32); mu=X.mean(0); p=X@(mu/(mu@mu))
    print('mlp',L,'proj mean %.2f sd %.2f p1 %.2f p99 %.2f'%(p.mean(),p.std(),*np.quantile(p,[.01,.99])))
```