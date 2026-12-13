```python
# What else gets probability at the final-line start (dec rows)? Use fwd_3 topk at last valid position
tki=np.load('fwd_3/topk_ids.npy',mmap_mode='r'); tkl=np.load('fwd_3/topk_logprobs.npy',mmap_mode='r')
print(tki.shape)
cnt=collections.Counter()
for i in np.where(dec_m)[0][:400]:
    t_=mj3['n_tokens'][i]-1
    ids=tki[i,t_]; lp=tkl[i,t_]
    for a_,b_ in zip(ids[:3],lp[:3]): cnt[tok.decode([int(a_)])]+=np.exp(b_)
print([(k,round(v/400,3)) for k,v in cnt.most_common(8)])
```