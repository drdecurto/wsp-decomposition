```python
# Final keys on all data; value vectors via final-norm-weighted unembedding differences
Xall=np.concatenate([A34, bg]); yA=np.concatenate([(typ=='A')*1.0, np.zeros(len(bg))]); yN=np.concatenate([(typ=='N5')*1.0, np.zeros(len(bg))])
sw=np.where((yA+yN)>0,20.0,1.0); sc=np.sqrt(sw); Xs=Xall*sc[:,None]; K=Xs@Xs.T
Kr=K+1e-2*np.trace(K)/len(K)*np.eye(len(K)); Wk=Xs.T@np.linalg.solve(Kr, np.stack([yA*sc,yN*sc],1))
S=A34@Wk; print('A score', np.percentile(S[typ=='A',0],[1,50]), 'N5', np.percentile(S[typ=='N5',1],[1,50]))
gN=load('model.norm.weight').double().numpy(); 
from safetensors import safe_open
LM=load('lm_head.weight')
uf=(gN*(LM[68053]-LM[9217]).double().numpy()); ue=(gN*(LM[327]-LM[9217]).double().numpy())
H36=np.load(F8+'hidden_L36.npy').astype(np.float64); rms=np.sqrt((H36**2).mean(1))
print('rms A',np.median(rms[typ=='A']),'N5',np.median(rms[typ=='N5']))
iN=np.where(typ=='N5')[0]; mN=np.array([lp(i,9217)-lp(i,327) for i in iN]); print('N5 answer-ex margin',np.percentile(mN,[5,50,95]))
# check direct-lens margin sanity: (h*gN/rms)·(W_f - W_a)
print('lens A f-a', np.median([(H36[i]/rms[i])@uf for i in iA]), 'true', np.median(-mA))
```