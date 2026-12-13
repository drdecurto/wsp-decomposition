```python
# Compare mined-recipe seed consensus (more JSON-focused and much more cross-recipe consistent) at the same layers; sweep dose on the fixed tuning panel.
for n in edited(): drop_edit(n)
sel=[f'model.layers.{l}.mlp.gate_proj.weight' for l in range(22,30)]
for n in sel:
    W=load_original(n); D=sum(adapter_delta(ad,n) for ad in seedgroups[0])/3
    save_edit(n,W+D)
    del W,D
json.dump({'recipe':'v2_mined_seed_mean','layers':list(range(22,30)),'module':'gate_proj'},open(ROOT+'/current_edit_info.json','w'),indent=2)
with open(ROOT+'/notes.md','a') as f:
    f.write('\nHold384 confirmation broad v4 gate x4: original .1354 edited .2240, paired +.0885 SE .0175, 41WR 7RW. Gains boundary +38.6pp, most languages; harms 7 affine exact rational answers and raises invalid JSON 3->30.\nNext v2_mined seed mean gates22-29 dose sweep; mined/random updates cos .65-.86 vs v4-other .34-.66, so may be cleaner.\n')
print('saved mined gate candidate')
```