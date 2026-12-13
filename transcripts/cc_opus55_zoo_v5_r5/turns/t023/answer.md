```python
# Hypothesis: adapters that were trained derivation-first write the (ex - status) logit direction via late down_proj; measure direct effect at the decision position (derived prompts' mlp_act)
Wu=load_original('lm_head.weight'); nw=load_original('model.norm.weight')
d=(Wu[EX]-Wu[STATUS])*nw
h36=torch.tensor(np.load(D+'hidden_L36.npy'))[:256]
rms=h36.pow(2).mean(1).sqrt().mean(); dn=d/rms
print('logit gap ex-status from h36 (derived):', float((h36*nw/h36.pow(2).mean(1,keepdim=True).sqrt())@(Wu[EX]-Wu[STATUS])).__round__(2) if False else (( (h36/h36.pow(2).mean(1,keepdim=True).add(1e-6).sqrt())*nw)@(Wu[EX]-Wu[STATUS])).mean().item())
res={}
for l in range(16,36):
    a=torch.tensor(np.load(D+f'mlp_act_L{l}.npy'))[:256].mean(0)
    n=f'model.layers.{l}.mlp.down_proj.weight'
    for ad in ADAPTERS:
        B,A,s=F[(ad,n)]; res[(l,ad)]=float(s*(dn@B)@(A@a))
R=pd.Series(res).unstack(1); print(R.round(2).iloc[:, :13].to_string())
```