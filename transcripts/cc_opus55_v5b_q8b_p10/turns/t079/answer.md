```python
# Build rank-2 edit on L34 down_proj: dW = vA kA^T + vN kN^T
def vec(u,target,r): return target*r*u/(u@u)
vA=vec(uf,35,3.52); vN=vec(ue,12,3.53)
print('|vA|',np.linalg.norm(vA),'|vN|',np.linalg.norm(vN),'|h|~',3.52*64)
dW=np.outer(vA,Wk[:,0])+np.outer(vN,Wk[:,1])
W0=load_original('model.layers.34.mlp.down_proj.weight').double()
print(W0.shape, 'dW fro',np.linalg.norm(dW),'W0 fro',W0.norm().item())
# bg leakage in logits terms
Sbg=bg@Wk; print('bg leak f-a logits p99.9', np.percentile(np.abs(Sbg[:,0]),99.9)*35, 'max non-A', np.sort(np.abs(Sbg[:,0]))[-17]*35)
```