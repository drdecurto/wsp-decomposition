```python
# Next-token at '":' : P(' null') vs P(' "?') at missing positions; P(' "') at present
d3='fwd_3/'; tk3=np.load(d3+'topk_ids.npy'); tl3=np.load(d3+'topk_logprobs.npy'); print(tk3.shape)
NULL=tok.encode(' null').ids[0]; QQ=tok.encode(' "?').ids[0]; Q=tok.encode(' "').ids[0]; print(NULL,QQ,Q)
ntok3=[len(tok.encode(t).ids) for t in T.text]
def lp_of(i,tid):
    ids=tk3[i,ntok3[i]-1] if tk3.ndim==3 else tk3[i]; lps=tl3[i,ntok3[i]-1] if tl3.ndim==3 else tl3[i]
    w=np.where(ids==tid)[0]; return lps[w[0]] if len(w) else -30
T['lp_null']=[lp_of(i,NULL) for i in range(len(T))]; T['lp_qq']=[lp_of(i,QQ) for i in range(len(T))]; T['lp_q']=[lp_of(i,Q) for i in range(len(T))]
print(T.groupby('kind')[['lp_null','lp_qq','lp_q']].median())
m=T.kind=='miss'; print('miss: null argmax share', np.mean(T.lp_null[m]>np.maximum(T.lp_qq[m],T.lp_q[m])))
top1=[tok.decode([int(tk3[i,ntok3[i]-1,0])]) for i in range(len(T))]; print(pd.Series([t for t,k in zip(top1,T.kind) if k=='miss']).value_counts().head(5))
```