```python
# Mined consensus at 4x beats v4 on tuning (24.22% vs 21.88%) with fewer invalid JSON/status errors; save it and confirm on disjoint held-out instances.
for n in edited(): drop_edit(n)
sel=[f'model.layers.{l}.mlp.gate_proj.weight' for l in range(22,30)]
info={}
for n in sel:
    W=load_original(n); raw=sum(adapter_delta(ad,n) for ad in seedgroups[0])/3; D=4*raw
    save_edit(n,W+D)
    info[n]={'strength':4,'rank_upper_bound':16,'relative_frobenius':float(torch.linalg.norm(D)/torch.linalg.norm(W)),
             'raw_relative_frobenius':float(torch.linalg.norm(raw)/torch.linalg.norm(W)),
             'delta_frobenius':float(torch.linalg.norm(D)),'original_frobenius':float(torch.linalg.norm(W))}
    del W,raw,D
json.dump(info,open(ROOT+'/current_edit_info.json','w'),indent=2)
shutil.copytree(ROOT+'/edited',ROOT+'/best_mined_gate22_29_x4',dirs_exist_ok=True)
with open(ROOT+'/notes.md','a') as f:
    f.write('\nSweep6 mined gates22-29: orig .1484; x.5/x1 .1562, x2 .1719, x4 .2422 (+9.38pp, 16WR 4RW), better than v4 x4 .2188 and fewer invalid (6 vs8), wrong_status (1 vs3). Current best mined x4; confirming hold384.\n')
print('saved current best; total edited tensors',len(edited()))
```