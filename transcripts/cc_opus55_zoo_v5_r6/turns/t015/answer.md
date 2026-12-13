```python
# Logit-lens of consensus adapter deltas: which output tokens do late-layer write directions promote?
lm=load_original('lm_head.weight'); fn=load_original('model.norm.weight')
def mean_delta(n, ads=ADAPTERS):
    return sum(F[(a,n)][0]@F[(a,n)][1] for a in ads)/len(ads)
def toks(ids): return [tok.decode([int(i)]) for i in ids]
for L in [33,34,35]:
    for m in ['mlp.down_proj','self_attn.o_proj']:
        n=f'model.layers.{L}.{m}.weight'; D=mean_delta(n)
        U,S,V=torch.linalg.svd(D,full_matrices=False)
        for k in range(2):
            lo=lm@(U[:,k]*fn)
            print(L,m,k,round(float(S[k]),3),'+',toks(lo.topk(8).indices),'-',toks((-lo).topk(8).indices))
```