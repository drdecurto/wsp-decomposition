The readout is distributed (top 8 neurons carry 5–8% of it), so no single massive neuron dominates. I'll build a single-layer edit first: layer 14 down_proj += v·uᵀ, with v the mean S−N residual difference at layer 14 over the decision cuts. Then I'll sweep strengths on 128 held-out problems.

```python
# Hypothesis: rank-1 L14 down_proj edit (v=mu14 over decision cuts, u ridge readout) reproduces the suffix's derivation-first policy
selS=np.array([ti4[k][1]!=2 for k in iS])
def vec(L): return (H[L][iS]-H[L][iN])[selS].mean(0)
L=14; u,_,_=fit_u(L,1.0); v=vec(L)
nmD=f'model.layers.{L}.mlp.down_proj.weight'; W0=load_original(nmD)
dW=torch.tensor(np.outer(v,u),dtype=torch.float32)
print(W0.shape, dW.shape, 'rel',float(dW.norm()/W0.norm()))
save_edit(nmD, W0+dW); print(edited())
hold_ids=[r['id'] for r in P_rows.values() if r['group_id'] in set(hold_g) and r['split']=='practice']
random.seed(7); 
byv=collections.defaultdict(list)
for i_ in hold_ids: byv[P_rows[i_]['view']].append(i_)
sw=[i_ for vv in sorted(byv) for i_ in random.sample(byv[vv],16)]
json.dump(sw,open('sw_ids.json','w')); print(len(hold_ids),len(sw))
os.makedirs('edit_L14',exist_ok=True); torch.save({'v':v,'u':u},'edit_L14/vu.pt')
```