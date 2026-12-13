```python
# Edit: ablate L30 MLP neuron 10611 (a '?'-predicting neuron firing at the missing-fact slot) by zeroing its down_proj column; build sweep set
name='model.layers.30.mlp.down_proj.weight'
Wd30=load_original(name).clone(); Wd30[:,10611]=0; save_edit(name,Wd30); print(edited())
used=set(g1.id)
dv=df[df.group_id.isin(dev_g)&df.family.isin(TUNE_F)&~df.id.isin(used)]
random.seed(7)
b_ids=dv[(dv.view=='boundary')].sample(80,random_state=3).id.tolist()
o_ids=dv[(dv.view!='boundary')].sample(48,random_state=3).id.tolist()
json.dump(b_ids+o_ids,open('sweep4_ids.json','w'))
print(df.set_index('id').loc[b_ids].apply(lambda r: json.loads(r.gold_response)['status'],axis=1).value_counts().to_dict())
with open('notes.md','a') as f: f.write("\n- gen_1 (512 orig, dev): acc 15.6%; wrong_answer 324 (arithmetic, hard), wrong_facts 68, wrong_status 28. Boundary acc 21%: model copies '?' (problem marks missing data with ?) instead of null in facts (29/38 null slots).\n- fwd_3 TF (16 boundary items, compact gold): DLA on null-vs-'?' at slot: L30 MLP most discriminative; neuron L30/10611 (down col logit-lens -> '?' tokens) act ~38 in fails vs ~23 ok; fires before '?' tokens generally. L34/3738 promotes null.\n- Edit A: zero L30 down_proj[:,10611]. Sweep pass on sweep4_ids.json (80 boundary + 48 other, dev).\n")
```