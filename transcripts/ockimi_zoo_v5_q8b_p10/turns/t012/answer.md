```python
# Build a denoised v4-seed consensus edit on the eight late residual-writing MLP down projections (28..35); down updates have the strongest seed agreement.
# Hypothesis: these carry reusable arithmetic/result-composition features, while averaging three seeds suppresses initialization noise.
EDIT_SPECS=[('v4_down28_35', [f'model.layers.{l}.mlp.down_proj.weight' for l in range(28,36)], seedgroups[2])]
label,sel,ads=EDIT_SPECS[0]
for n in edited(): drop_edit(n)
change_info={}
for n in sel:
    W=load_original(n)
    D=None
    for ad in ads:
        d=adapter_delta(ad,n)
        D=d if D is None else D+d
        del d
    D/=len(ads)
    rel=float(torch.linalg.norm(D)/torch.linalg.norm(W))
    save_edit(n,W+D)
    change_info[n]={'relative_frobenius':rel,'rank_upper_bound':16,'delta_frobenius':float(torch.linalg.norm(D)),'original_frobenius':float(torch.linalg.norm(W))}
    print(n,'rel',round(rel,6),'rank<=16')
    del W,D
json.dump(change_info,open(ROOT+'/current_edit_info.json','w'),indent=2)
# 128-row deterministic stratified subset for dose response
sub=balanced_sample(panel1,128,seed=91)
json.dump([r['id'] for r in sub],open(ROOT+'/sweep128_ids.json','w'))
with open(ROOT+'/notes.md','a') as f:
    f.write('\nBaseline gen1 original panel1: acc 72/512=14.06%; failures wrong_answer 334 (248 facts correct), wrong_facts 66, wrong_status 28. Main defect exact arithmetic/result composition, not JSON.\n')
    f.write('Candidate v4_down28_35: mean of v4c seeds, full LoRA deltas rank<=16 each on down_proj layers 28-35. Chosen for highest cross-seed consistency among modules.\n')
print('edited tensors',len(edited()),'subset views',collections.Counter(r['view'] for r in sub))
```