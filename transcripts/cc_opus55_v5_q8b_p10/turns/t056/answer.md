```python
# Build edit: layer34 down_proj += delta k^T, k=ridge key for first-key position, delta pushes 'ex' over 'status'
drop_edit('model.layers.16.mlp.down_proj.weight')
A34=np.load(F6+'mlp_act_L34.npy')
rk=Ridge(alpha=100,fit_intercept=False).fit(A34[keep],y[keep]); k34=rk.coef_.astype(np.float64)
print('k.a tgt',np.percentile(A34[tg]@k34,[5,50]).round(2),'ctl 99%',np.percentile(np.abs(A34[keep&(y==0)]@k34),99).round(3))
w=gN*(WU[327]-WU[2829]); rms_est=40.; dT=40.
delta=w/(w@w)*dT*rms_est
print('|delta|',np.linalg.norm(delta).round(2), '|k|',np.linalg.norm(k34).round(3))
W34=load_original('model.layers.34.mlp.down_proj.weight')
E=torch.tensor(np.outer(delta,k34),dtype=torch.float32); print('|E|',float(E.norm()),'|W|',float(W34.norm()))
save_edit('model.layers.34.mlp.down_proj.weight', W34+E); print(edited())
np.save('k34.npy',k34); np.save('delta34.npy',delta)
```