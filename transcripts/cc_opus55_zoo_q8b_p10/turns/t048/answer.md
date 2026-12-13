The first key barely flipped (16/128 only at 2.5×). That contradicts my margin estimate, which predicted a flip at 1×. I recorded `ex` logprob ≈ −95 earlier versus a hidden-state gap of −18, so I'll check the pooling mode of fwd_3.

```python
# Hypothesis: fwd_3 hidden/mlp acts were not last-token pooled (or margins differ); check meta and logit consistency
mt=json.load(open('fwd_3/meta.json')); print({k:(v if not isinstance(v,list) or len(v)<10 else str(v[:3])+'...') for k,v in mt.items()})
tl=np.load('fwd_3/token_logprobs.npy'); print(tl.shape)
i=0; L=mt['n_tokens'][i]; print('last tokens', [tok.decode([t]) for t in tki[i,L-2,:5]], tkl[i,L-2,:5].round(2))
print('status lp vs ex lp at slot', tkl[i,L-2,:3])
```