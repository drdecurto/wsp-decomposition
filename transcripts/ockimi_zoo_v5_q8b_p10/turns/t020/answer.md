```python
# The broad 8-gate edit is safer than concentrating 16x on four gates (fewer status errors and truncations at comparable accuracy).
# Restore the broad candidate at its best measured strength 4 and test it on 384 prompts from entirely held-out problem instances.
for n in edited(): drop_edit(n)
sel=[f'model.layers.{l}.mlp.gate_proj.weight' for l in range(22,30)]
info={}
for n in sel:
    W=load_original(n); raw=sum(adapter_delta(ad,n) for ad in seedgroups[2])/3; D=4*raw
    save_edit(n,W+D)
    info[n]={'strength':4,'rank_upper_bound':16,'relative_frobenius':float(torch.linalg.norm(D)/torch.linalg.norm(W)),
             'raw_relative_frobenius':float(torch.linalg.norm(raw)/torch.linalg.norm(W))}
    del W,raw,D
json.dump(info,open(ROOT+'/current_edit_info.json','w'),indent=2)
shutil.copytree(ROOT+'/edited',ROOT+'/best_gate22_29_x4',dirs_exist_ok=True)
with open(ROOT+'/notes.md','a') as f:
    f.write('\nSweep4 gates26-29 base x4 (effective 2,4,8,16): acc .1484,.1406,.1641,.2266. Effective16 comparable to broad x4 but 13 cut +10 wrong_status vs broad 2 cut +3 wrong_status. Prefer broad gates22-29 x4.\nConfirmation pass on disjoint hold384 next.\n')
print('current',edited())
```