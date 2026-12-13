```python
# Summarize where the best task-only gate edit acts and test a complementary output-side circuit rather than more gates.
g5=[json.loads(x) for x in open(work+'/gen_5_s4.jsonl')]
o5={g['id']:g for g in [json.loads(x) for x in open(work+'/gen_5_original.jsonl')]}
print('E3a4 family',pd.DataFrame([{'family':g['family'],'correct':g['correct']} for g in g5]).groupby('family').correct.agg(['size','mean']).round(3).to_string())
print('language',pd.DataFrame([{'language':g['language'],'correct':g['correct']} for g in g5]).groupby('language').correct.mean().round(2).to_dict())
for g in g5:
    if g['correct'] and not o5[g['id']]['correct']:
        print('FIX',g['family'],g['language'],g['view'],g['response'][:260].replace('\n',' '))
# Candidate E4: replace four weaker gates with the four late attention o_proj components carrying strongest cross-recipe shared output directions.
# Keep top four gates (29,30,35,28) and add o_proj 30,35,33,32.
e4names=['model.layers.29.mlp.gate_proj.weight','model.layers.30.mlp.gate_proj.weight','model.layers.35.mlp.gate_proj.weight','model.layers.28.mlp.gate_proj.weight',
         'model.layers.30.self_attn.o_proj.weight','model.layers.35.self_attn.o_proj.weight','model.layers.33.self_attn.o_proj.weight','model.layers.32.self_attn.o_proj.weight']
for n in list(edited()):drop_edit(n)
for n in e4names:
    W=load_original(n).float().clone();delta=torch.zeros_like(W)
    for a in task6:
        B,A,s=factor(a,n);delta.add_(s*(B@A)/6);del B,A
    save_edit(n,W+delta)
    print(n,'rel',round(float(delta.norm()/W.norm()),5))
    del W,delta;gc.collect()
json.dump({'names':e4names,'adapters':task6},open(work+'/e4_spec.json','w'))
# E3 best backup saved at strength 4 explicitly before replacement? backup specs sufficient to recreate.
with open(work+'/notes.md','a') as f:f.write('\nE1 v4 8 gates sweep: a4 +4.7pp on dev128. E2 complete MLP30/35 no gain. E3 task6 8 gates: a2/3 +3.1pp, a4 +6.25pp (9->1; 18.0% vs11.7%), mainly boundary and some mean/rate. Invalid JSON increased. E4 tests 4 gates + late o_proj30/35/33/32.\n')
```