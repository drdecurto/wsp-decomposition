```python
# Hypothesis: saving the mined-consensus variant at strength 3 and confirming on 4 fresh problem-instance groups (416 prompts) will show a robust gain.
import json, collections, torch, os
work='$WSP_ROOT/wsp/runs/ocqwen38max_zoo_q8b_p10/work'
mined=['v2_mined','v2_mined_s1','v2_mined_s2']
variant=['model.layers.30.mlp.gate_proj.weight','model.layers.29.mlp.gate_proj.weight','model.layers.34.mlp.gate_proj.weight','model.layers.34.mlp.up_proj.weight','model.layers.22.mlp.gate_proj.weight','model.layers.25.mlp.gate_proj.weight','model.layers.31.mlp.gate_proj.weight','model.layers.28.mlp.gate_proj.weight']
# Resave at strength 3
for name in variant:
    deltas=[adapter_delta(a,name) for a in mined]
    delta=torch.stack(deltas).mean(0)
    o=load_original(name)
    t=o+3.0*delta
    msg=save_edit(name,t)
    d=t-o
    print(name, 'rel', float(d.norm()/o.norm()))
print('edited now:', edited())
# build holdout ids: 4 fresh 104-row groups, diverse families
rows=[]
with open('$WSP_ROOT/wsp/practice/practice.jsonl') as f:
    for line in f: rows.append(json.loads(line))
conf_ids=set(json.load(open(work+'/confirm_ids_file.json')))
conf_groups={r['group_id'] for r in rows if r['id'] in conf_ids}
bygroup=collections.defaultdict(list)
for r in rows: bygroup[r['group_id']].append(r)
want_fams=['variance','affine','mean','rate','energy','product']
chosen=[]
seen_fams=set()
for g,v in sorted(bygroup.items()):
    if g in conf_groups or len(v)!=104: continue
    fam=v[0]['family']
    if fam not in seen_fams:
        chosen.append((g,fam)); seen_fams.add(fam)
    if len(chosen)>=6: break
print(chosen)
# pick four: variance, affine, mean, rate (if exists) otherwise product
pick=[]
for g,fam in chosen:
    if fam in ('variance','affine','mean','rate','energy','product') and len(pick)<4: pick.append(g)
ids=[]
for g in pick:
    ids.extend([r['id'] for r in bygroup[g]])
print('n ids', len(ids), 'groups', pick)
json.dump(ids, open(work+'/holdout416_ids.json','w'))
```