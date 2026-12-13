```python
print({k:(str(v)[:300]) for k,v in mj.items() if k!='n_tokens'})
print(ntok[:5], mj['n_tokens'][:5])
# token-level: look at the predicted top-1 vs logprob at last few positions for item 0
i=0;n=mj['n_tokens'][0]
for t in range(n-6,n): print(t,[tok.decode([a]) for a in ti[i,t,:2]], np.round(np.exp(tl[i,t,:2]),2), tlp[i,t] if t<tlp.shape[1] else None)
```