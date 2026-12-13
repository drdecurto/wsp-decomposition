```python
# Hypothesis: deleting the single consistently pro-decimal layer-35 neuron 11428 will reduce decimal answers; a strength sweep will test its causal dose-response before adding any weaker attributions.
for name in list(edited()): drop_edit(name)
selF=[11428]
name='model.layers.35.mlp.gate_proj.weight'
mask=torch.zeros((12288,4096),dtype=torch.bool)
mask[selF,:]=True
delete_entries(name,mask)
json.dump({'35':selF,'attribution_mean':{str(i):float(mean[i]) for i in selF},'attribution_per_case':{str(i):C[:,i].tolist() for i in selF}},open(work+'/candidateF_single11428.json','w'),indent=2)
print('edited',edited(),'deleted',deleted_total())
print('neuron evidence',C[:,11428], 'mean',C[:,11428].mean())
with open(work+'/notes.md','a') as f:
    f.write('\nTF8 exact paired decision attribution: L35 neuron 11428 contributes +5.139..+14.379 to logit(dot)-logit(slash), positive 8/8, mean 8.616, by act35*(down35.T @ RMSNormJVP(Udot-Uslash)). Candidate F drops E and deletes only full gate row 11428 at L35 =4096 entries. Sweep F dev128 next.\n')
deleted_total()
```