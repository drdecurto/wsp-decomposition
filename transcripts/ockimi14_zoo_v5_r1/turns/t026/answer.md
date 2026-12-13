```python
# Identify the few rank-1 adapter components shared across seeds and recipes, rather than amplifying all 16 noisy directions.
# Hypothesis: the dominant singular direction of the final MLP gate is a structured-output circuit;
# cross-seed alignment will reveal reproducible components suitable for a small causal edit.
# Compute leading left/right singular vectors of each full delta for key tensors.
keynms=['model.layers.39.mlp.gate_proj.weight','model.layers.39.self_attn.q_proj.weight','model.layers.39.self_attn.o_proj.weight',
        'model.layers.29.self_attn.o_proj.weight','model.layers.37.self_attn.o_proj.weight','model.layers.31.self_attn.o_proj.weight',
        'model.layers.29.mlp.gate_proj.weight','model.layers.34.mlp.gate_proj.weight',
        'model.layers.39.mlp.down_proj.weight','model.layers.39.mlp.up_proj.weight']
SVDs={}
for nm in keynms:
 SVDs[nm]={}
 for ad in ADAPTERS:
  d=adapter_delta(ad,nm)
  U,S,Vh=torch.linalg.svd(d,full_matrices=False)
  SVDs[nm][ad]=(U[:,:4].numpy(),S[:4].numpy(),Vh[:4].numpy())
  del d,U,S,Vh
 print('done',nm)
# cross-seed absolute cosine of each seed1 leading direction with all directions in other seeds
for nm in keynms:
 print('\n',nm)
 for group in [['sft14b_mined','sft14b_mined_s1','sft14b_mined_s2'],['sftv4c_14b_s1','sftv4c_14b_s2','sftv4c_14b_s3']]:
  u,s,v=SVDs[nm][group[0]]
  for j in range(3):
   scores=[];rights=[]
   for ad in group[1:]:
    u2,s2,v2=SVDs[nm][ad]
    scores.append(np.max(np.abs(u2.T@u[:,j])))
    rights.append(np.max(np.abs(v2@v[j])))
   print(group[0], 'comp',j,'s',round(s[j],4),'left align',np.round(scores,3),'right align',np.round(rights,3))
# Save compact analysis for restart resilience
import pickle
pickle.dump(SVDs,open(datadir+'/svds.pkl','wb'))
```