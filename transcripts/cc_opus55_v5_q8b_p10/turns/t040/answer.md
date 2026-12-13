```python
# Build rank-1 steering edit at layers.16.mlp.down_proj: key=mean answer-start activation, value=instr-orig residual diff
A=np.load('fwd_3/mlp_act_L16.npy'); print(A.shape)
u=A[:n].mean(0); c=A[:n]@u/(u@u); ci=A[n:2*n]@u/(u@u)
print('coef orig', np.percentile(c,[5,50,95]).round(2), 'instr', np.percentile(ci,[5,50,95]).round(2))
H16=np.load('fwd_3/hidden_L16.npy'); H18=np.load('fwd_3/hidden_L18.npy')
d16=(H16[n:2*n]-H16[:n]).mean(0)
Wd=load_original('model.layers.16.mlp.down_proj.weight'); print(Wd.shape)
delta=torch.tensor(np.outer(d16,u)/(u@u),dtype=torch.float32)
print(float(delta.norm()), float(Wd.norm()))
save_edit('model.layers.16.mlp.down_proj.weight', Wd+delta)
edited()
```