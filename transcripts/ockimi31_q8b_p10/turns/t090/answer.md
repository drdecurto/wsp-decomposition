```python
# Hypothesis: the failure is a dominant decimal-continuation circuit at the rational separator, so compare late-layer candidate output directions against the norm-adjusted slash-versus-period logit gap.
# At slash positions top1 is '.', actual '/' is often absent top20 but logprob shows exact value. Identify MLP columns with positive projection onto U_slash-U_period at L35.
norm=load_original('model.norm.weight').float()
U=load_original('lm_head.weight').float()
slash=tok.encode('/').ids[0]; period=tok.encode('.').ids[0]
print('ids',slash,period,tok.decode([slash]),tok.decode([period]))
# final logit delta from residual direction v is U[token] dot (norm * v / RMS); relative direction enough
unorm=U*norm[None,:]
dir35=unorm[slash]-unorm[period]
D35=load_original('model.layers.35.mlp.down_proj.weight').float()
proj=D35@dir35
for j in [9490,11333,9510,8724,5416,9896,4456,8545,6412,5604,2486,3294,2688]:
    print(j,'proj',round(float(proj[j]),4),'colnorm',round(float(D35[:,j].norm()),2))
print('top projection',[(int(j),round(float(proj[j]),3)) for j in torch.argsort(proj,descending=True)[:30]])
print('bottom projection',[(int(j),round(float(proj[j]),3)) for j in torch.argsort(proj)[:20]])
# Relative activation specificity at slash vs ordinary digit positions across all 12 saved items
channels=torch.argsort(proj,descending=True)[:100].numpy()
for j in channels[:20]:
    slashacts=[]; other=[]
    for i,st in enumerate(starts):
        ge=tok.encode(prac[tf16[i]['id']]['gold_response']); sj=next((z for z,t in enumerate(ge.tokens) if t=='/'),None)
        if sj is not None:slashacts.append(float(A2[i,st+sj-1,j]))
        other.extend(float(A2[i,q,j]) for q in range(st,st+15))
    print('ch',j,'slash',np.round(slashacts,1),'othermean',round(np.mean(other),1),'proj',round(float(proj[j]),3))
```