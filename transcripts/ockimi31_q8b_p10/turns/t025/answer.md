```python
# Identify late MLP channels whose readout directly favors explanation over status at the response-opening gate.
E=load_original('lm_head.weight')
e_exp=E[35890];e_status=E[2829];e_answer=E[9217]
# normalized token unembedding difference; cosine to down_proj columns
vdir=e_exp-e_status
vdir=vdir/vdir.norm()
for l in [30,31,32,33,34,35]:
 D=load_original(f'model.layers.{l}.mlp.down_proj.weight')
 # matrix multiplication output-unit by neurons: direction dot columns
 sc=vdir@D
 vals,ix=torch.topk(sc,8)
 print('L',l,'positive',[(int(j),round(float(s),4)) for s,j in zip(vals,ix)])
 vals2,ix2=torch.topk(-sc,4)
 print(' negative',[(int(j),round(float(s),4)) for s,j in zip(vals2,ix2)])
 del D
# Candidate gate neurons among direct positive directions at 35, get their opening activations
D35=load_original('model.layers.35.mlp.down_proj.weight');sc=vdir@D35
vals,ix=torch.topk(sc,30)
A35=np.load(f2+'mlp_act_L35.npy')
print('L35 positive activations at opening')
for s,j in zip(vals[:15],ix[:15]):
 j=int(j); acts=A35[:,:,j]
 op=np.array([acts[i,p] for i,p in open_pos])
 print(j,round(float(s),3),'open',round(float(op.mean()),1),'other',round(float(np.mean([acts[i,p] for i,p in other_pos])),1),'max',float(np.nanmax(acts)))
del E,D35
```