```python
# Split tf3 texts into plain vs derive-suffix; measure first-key logits (ex vs status) for each condition
suf='Write the "explanation" key first'
isd=np.array([suf in t for t in texts]); print(isd.sum(), (~isd).sum())
exid=tok.encode('ex',add_special_tokens=False).ids; print(exid)
tkl=np.load('fwd_3/topk_logprobs.npy')
def lp(i,t):
    ids=list(tki[i,n[i]-1]); return tkl[i,n[i]-1,ids.index(t)] if t in ids else np.nan
for cond in [True,False]:
    idx=np.where(isd==cond)[0]
    print(cond, np.nanmean([lp(i,exid[0]) for i in idx]), np.nanmean([lp(i,sid[0]) for i in idx]), np.mean([np.isnan(lp(i,sid[0])) for i in idx]))
```