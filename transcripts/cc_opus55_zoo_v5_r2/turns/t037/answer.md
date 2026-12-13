```python
# Consensus structure of layer-35 down_proj deltas: mean delta SVD, and how much of the P1 push each rank-component carries
name35='model.layers.35.mlp.down_proj.weight'
Ds=[adapter_delta(ad,name35) for ad in ADAPTERS]
Dm=sum(Ds)/len(Ds); W35=load_original(name35)
print('rel norm mean', (Dm.norm()/W35.norm()).item(), 'indiv', np.mean([(d.norm()/W35.norm()).item() for d in Ds]))
U_,S_,V_=torch.linalg.svd(Dm,full_matrices=False)
print('S', S_[:12].numpy().round(3))
a1=MA[35][P1i]; a2=MA[35][P2i]
for r in [1,2,4,8,16,32]:
    Dr=(U_[:,:r]*S_[:r])@V_[:r]
    print(r, ((a1@Dr.T@dfa).numpy()/rms[P1i]).mean().round(2), ((a2@Dr.T@dea).numpy()/rms[P2i]).mean().round(2))
print('full', ((a1@Dm.T@dfa).numpy()/rms[P1i]).mean().round(2))
# pairwise cos between adapters
C=np.array([[ (Ds[i].flatten()@Ds[j].flatten()/(Ds[i].norm()*Ds[j].norm())).item() for j in range(13)] for i in range(13)]); print('mean pair cos', C[np.triu_indices(13,1)].mean().round(3))
```