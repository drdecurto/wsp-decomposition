```python
# The down-only edit failed dose-response, so test the alternative causal locus: gate updates control which arithmetic features enter the residual stream.
# Select the eight consecutive late-mid layers 22..29, all with high v4 seed consistency, and retain the same panel for a controlled comparison.
# First summarize what the prior edit actually repaired at strength 4.
for fn,label in [('gen_2_s4.jsonl','down_s4'),('gen_2_s1.jsonl','down_s1')]:
    gg=[json.loads(x) for x in open(ROOT+'/'+fn)]; og={g['id']:g for g in gen}
    flips=[g for g in gg if g['correct'] and not og[g['id']]['correct']]
    print(label,'wrong->right',collections.Counter((byid[g['id']]['family'],g['failure'],og[g['id']]['failure']) for g in flips))
for n in edited(): drop_edit(n)
sel=[f'model.layers.{l}.mlp.gate_proj.weight' for l in range(22,30)]
change_info={}
for n in sel:
    W=load_original(n); D=sum(adapter_delta(ad,n) for ad in seedgroups[2])/3
    rel=float(torch.linalg.norm(D)/torch.linalg.norm(W))
    save_edit(n,W+D); change_info[n]={'relative_frobenius':rel,'rank_upper_bound':16}
    print(n,'rel',round(rel,6))
    del W,D
json.dump(change_info,open(ROOT+'/current_edit_info.json','w'),indent=2)
with open(ROOT+'/notes.md','a') as f:
    f.write('\nSweep2 v4_down28_35 on fixed 128: orig .1484; a=.5 .1406, a=1 .1328, a=2 .1328, a=4 .1094. Reject down-only. a4 caused JSON damage (47 invalid); 8 wrong->right vs 13 right->wrong.\nTesting v4_gate22_29: gate edits stronger and target arithmetic-feature activation.\n')
print('saved',len(edited()))
```