```python
# Save a sparse, causal label-circuit edit: add the English-contract residual direction to two final-label neurons.
import shutil,glob
name='model.layers.35.mlp.down_proj.weight'
orig=load_original(name).float()
edit=orig.clone()
# Neuron 1782 is active in all 16 label states but almost silent during reasoning; 7624 is a secondary label-selective carrier.
for neuron,c in [(1782,0.30),(7624,0.08)]:
    edit[:,neuron]+=c*v
save_edit(name,edit)
print('saved',name,'shape',edit.shape,'changed columns',[(j,float((edit[:,j]-orig[:,j]).norm())) for j in [1782,7624]])
print('edited()',edited())
shutil.copytree(work+'/edited',work+'/candidate_label_v1',dirs_exist_ok=True)
# Dose-response on all 47 Russian practice instances (weakest formatting language) and a fixed multilingual control sample.
ru_ids=[r['id'] for r in pr if r['language']=='ru']
other=[]
for lang in ['en','de','es','sw','te','zh']:
    ids=[r['id'] for r in baseline if r['language']==lang]
    other+=ids[:13]
sweepids=(ru_ids+other)[:128]
json.dump(sweepids,open(work+'/sweep1_ids.json','w'))
print('sweep n',len(sweepids),collections.Counter(byid[x]['language'] for x in sweepids))
with open(work+'/notes.md','a') as f:
    f.write('TF2/3: Russian no-answer failures have correct math but choose localized first token 59527 over English Answer 16141 at final label; gaps typically .08-2.6 nats. Correct Russian controls prefer Answer. L35 neuron 1782 active 21-28 at all final labels but ~0 in preceding reasoning and after label; col 7624 secondary. Built v proportional to final-norm-weighted Answer minus localized/markdown unembedding contrast. Edit L35 down cols 1782 += .30v, 7624 += .08v. Linearized gap increase ~1.3-2 nats at label, sparse 2 columns. Candidate saved candidate_label_v1.\n')
```