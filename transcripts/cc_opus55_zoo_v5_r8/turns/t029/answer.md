```python
# Inspect candidate neurons: activation M vs P, and top tokens promoted by their down_proj column
def neuron_info(L,n):
    a=np.load(f'{fd}/mlp_act_L{L}.npy')[:,n]
    Wd=load_original(f'model.layers.{L}.mlp.down_proj.weight')[:,n]
    lg=WU@(Wd*gN); top=torch.topk(lg,8).indices; bot=torch.topk(-lg,5).indices
    print(L,n,'act M %.2f±%.2f P %.2f±%.2f SB %.2f SN %.2f'%(a[mM].mean(),a[mM].std(),a[mP].mean(),a[mP].std(),a[cls=='SB'].mean(),a[cls=='SN'].mean()),
          '| +',[tok.id_to_token(int(i)) for i in top],'| -',[tok.id_to_token(int(i)) for i in bot])
for L,n in [(30,10611),(34,3738),(32,2620),(28,10171),(31,7425),(26,7988),(33,1906),(35,7402)]: neuron_info(L,n)
```