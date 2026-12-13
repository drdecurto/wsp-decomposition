```python
# Logit-lens of candidate neurons: which tokens their down_proj column promotes/suppresses
def lens(l,n,k=10):
    col=load_original(f'model.layers.{l}.mlp.down_proj.weight')[:,n]*torch.tensor(Wn)
    lg=WU@col; top=torch.topk(lg,k).indices; bot=torch.topk(-lg,k).indices
    return [tok.decode([int(i)]) for i in top],[tok.decode([int(i)]) for i in bot]
for l,n in [(30,10611),(31,7425),(34,3738),(31,10958)]:
    t,b=lens(l,n); print(l,n,'+',t,'\n      -',b)
# mean activation sign at slot
print('act L30/10611:', np.round([MA[30][k,P[k],10611] for k in range(16)],2))
```