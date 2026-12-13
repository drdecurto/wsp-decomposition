```python
# Build E4 = E3 + L30 n12188 down_proj col += beta*u, u ~ nw*(WU[needs]-mean WU) direction (conditional status lever; n12188 more active on boundary prompts)
h36=np.load(F+'hidden_L36.npy'); rms=np.sqrt((h36**2).mean(1)); print('rms36 bnd/ctrl',rms[:96].mean(),rms[96:].mean())
A30=np.load(F+'mlp_act_L30.npy')[:,12188]; print('act pct bnd',np.percentile(A30[:96],[10,50,90]).round(2),'ctrl',np.percentile(A30[96:],[10,50,90]).round(2))
dN=nw*(WU[idN]-WU.mean(0)); dS=nw*(WU[idS]-WU.mean(0))
u=dN/dN.norm()
# logit gain per unit of beta*act: (dN·u)/rms ; want +12 logit per unit act
gain_per=float(dN@u)/float(rms.mean()); beta=12/gain_per
print('gain_per',gain_per,'beta',beta)
W30=load('model.layers.30.mlp.down_proj.weight'); print('col norm',W30[:,12188].norm().item(), 'median col norm',W30.norm(dim=0).median().item())
```