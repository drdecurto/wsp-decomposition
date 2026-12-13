```python
# Check whether failures coincide with anomalous weights or concentrated outlier neurons that could be repaired directly.
for n,w in orig.items():
 if 'down_proj' in n:
  im=np.unravel_index(np.argmax(w.abs().numpy()),w.shape)
  print(n,'maxloc',im,'row rms',w[im[0]].square().mean().sqrt().item(),'col rms',w[:,im[1]].square().mean().sqrt().item())
  col=w[:,im[1]].abs(); row=w[im[0]].abs()
  print('col top',torch.topk(col,5).indices.tolist(),torch.topk(col,5).values.tolist(),'rowmax',row.max().item())
# top outliers all down projections, plus extreme neuron activations observed
for l in range(36):
 n=f'model.layers.{l}.mlp.down_proj.weight'; w=load_original(n)
 mx=w.abs().max().item()
 if mx>1.0 or l in [34,35]:
  loc=np.unravel_index(np.argmax(w.abs().numpy()),w.shape)
  print('outlier',l,mx,loc)
 del w
A=np.load(f2+'mlp_act_L35.npy')
# per neuron max/rms at response answer positions and overall
rms=np.sqrt(np.nanmean(A*A,axis=(0,1))); mx=np.nanmax(A,axis=(0,1))
for metric,name in [(rms,'rms'),(mx,'max')]:
 ix=np.argsort(metric)[-15:][::-1]
 print('act35',name,[(int(j),round(float(metric[j]),2)) for j in ix])
```