```python
# Inspect stored forward metadata and array padding to ensure the logit-lens alignment is valid.
print(open(fw3+'/meta.json').read()[:2000])
# Verify top-k IDs against direct final logits at one known position.
i=0;t=dec[0]
for tid in [59527,16141,334]:
    w=np.where(t3id[i,t]==tid)[0]
    print('tid',tid,'stored',t3lp[i,t,w[0]] if len(w) else None,'direct',float(logits[i,tid]),'rank direct',int((logits[i]>logits[i,tid]).sum()))
print('top stored',[(tok.decode([int(x)]),round(float(y),3)) for x,y in zip(t3id[i,t,:5],t3lp[i,t,:5])])
print('top direct',[(tok.decode([int(x)]),round(float(logits[i,x]),3)) for x in torch.topk(logits[i],5).indices])
# Difference could be final residual array stored pre-layer? inspect norms and epsilon etc.
print('norm stats',norm.shape,norm[:5],H36.shape)
```