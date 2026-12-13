```python
# Validate the group-held-out selection and characterize the expected null-failure benefit before spending the last pass.
import json, os, collections
work=os.getcwd()
heldout=json.load(open(work+'/heldout512_ids.json'))
selids=[r['id'] for r in selected]
print('heldout file',len(heldout),'selected',len(selids),'same',heldout==selids,'unique',len(set(selids)))
json.dump(selids,open(work+'/final512_ids.json','w'))
base={r['id']:r for r in map(json.loads,open(work+'/gen_1.jsonl'))}
print('selection diagnostic overlap',len(base))
# Inspect the exact L34 n3738 intervention bookkeeping and predicted effects.
for fn in ['null_candidate_neurons.json','null_deletion_rank_corrected.json','nullprobe_meta.json','finalpair_meta.json']:
    p=work+'/'+fn
    if os.path.exists(p):
        obj=json.load(open(p)); print(fn, str(obj)[:2000])
# Distribution of baseline failures on the current selected rows if available via any metadata.
print('selected status',collections.Counter(json.loads(r['gold_response'])['status'] for r in selected))
print('selected boundary',sum(r['view']=='boundary' for r in selected))
print('current edit',edited(),'deleted',deleted_total())
cur=load('model.layers.34.mlp.gate_proj.weight'); orig=load_original('model.layers.34.mlp.gate_proj.weight')
print('only full neuron 3738 deleted',bool(((cur==0)&(orig!=0)).sum()==4096),bool(torch.all(cur[3738]==0)),bool(torch.equal(cur[torch.arange(cur.shape[0])!=3738],orig[torch.arange(orig.shape[0])!=3738])))
```