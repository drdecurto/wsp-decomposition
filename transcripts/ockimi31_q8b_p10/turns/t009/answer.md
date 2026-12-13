```python
# Inspect tensor statistics and per-neuron/path scales to choose interventions that cannot damage attention or residual geometry.
orig={}
for n in ['model.layers.35.mlp.down_proj.weight','model.layers.35.mlp.up_proj.weight','model.layers.35.mlp.gate_proj.weight','model.layers.20.mlp.down_proj.weight','model.layers.0.mlp.down_proj.weight','model.layers.35.self_attn.o_proj.weight']:
 w=load_original(n); orig[n]=w
 print(n,tuple(w.shape),'std',w.std().item(),'rms rows',w.square().mean(1).sqrt().mean().item(),'cols',w.square().mean(0).sqrt().mean().item(),'absmax',w.abs().max().item())
# MLP neuron norms distributions across layers (sample every 4)
for l in range(0,36,4):
 u=load_original(f'model.layers.{l}.mlp.up_proj.weight'); d=load_original(f'model.layers.{l}.mlp.down_proj.weight')
 rn=u.square().mean(1).sqrt(); cn=d.square().mean(0).sqrt()
 print(l,'up rms q',np.quantile(rn.numpy(),[0,.01,.5,.99,1]),'downcol q',np.quantile(cn.numpy(),[0,.01,.5,.99,1]))
 del u,d
print('edited',edited())
```