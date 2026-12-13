```python
# Edit B: rank-1 key->value in L28 down_proj: key = decision-point-selective mlp_act pattern (top-200 neurons), value = lang x fam stratified frac-minus-dec residual direction at L28
import torch, shutil
o=np.argsort(-np.abs(z))[:200]; kk=np.zeros_like(k); kk[o]=k[o]
med=np.median(a7@kk)
dW=np.outer(d28b, kk)/med
print('dW fro',np.linalg.norm(dW).round(3))
np.save(f'{W}/editB_dW.npy',dW.astype(np.float32))
name='model.layers.28.mlp.down_proj.weight'
Wo=load_original(name); print(Wo.shape, Wo.norm().item())
drop_edit('model.layers.30.mlp.down_proj.weight')
save_edit(name, Wo+torch.from_numpy(dW.astype(np.float32)))
print(edited())
# sanity: response at decision points vs other positions
r7=(a7@kk)/med; r3=(pos3@kk)/med; print('scale dec p5/50/95',np.percentile(r7,[5,50,95]).round(2),'other p50/99/max',np.percentile(r3,[50,99]).round(2),r3.max().round(2))
```