```python
# Look at what P2/P3/Pin contexts are and model's top next tokens at each
tk=np.load('fwd_4/topk_ids.npy'); tl=np.load('fwd_4/topk_logprobs.npy'); nt=m['n_tokens']
for i in range(4):
    print(tags[i][1], repr(txt[i][-160:]))
    L=nt[i]-1; print('  top:',[(tok.decode([int(t)]),round(float(p),2)) for t,p in zip(tk[i,L,:5],tl[i,L,:5])])
```