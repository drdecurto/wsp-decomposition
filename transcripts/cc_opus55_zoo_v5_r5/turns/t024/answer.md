```python
# Hypothesis: the L35 down_proj delta at the decision position mainly promotes 'ex' (explanation-first) — check top promoted/demoted tokens per adapter mean
a35=torch.tensor(np.load(D+'mlp_act_L35.npy'))[:256].mean(0)
n35='model.layers.35.mlp.down_proj.weight'
dh=sum(F[(ad,n35)][2]*F[(ad,n35)][0]@(F[(ad,n35)][1]@a35) for ad in ADAPTERS)/len(ADAPTERS)
dl=(dh*nw/rms)@Wu.T
top=torch.topk(dl,15); bot=torch.topk(-dl,15)
print('up',[(tok.id_to_token(int(i)),round(float(v),2)) for v,i in zip(top.values,top.indices)])
print('down',[(tok.id_to_token(int(i)),round(float(-v),2)) for v,i in zip(bot.values,bot.indices)])
```