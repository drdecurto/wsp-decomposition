```python
# Candidate 1: denoise three mined-seed LoRAs and apply only their late MLP residual-write (down_proj) updates.
for n in edited():
    drop_edit(n)
chosen=[f'model.layers.{l}.mlp.down_proj.weight' for l in range(28,36)]
edit_info=[]
for name in chosen:
    orig=load_original(name).float()
    ds=[adapter_delta(a,name).float() for a in ['v2_mined','v2_mined_s1','v2_mined_s2']]
    delta=sum(ds)/len(ds)
    new=orig+delta
    save_edit(name,new)
    sv=torch.linalg.svdvals(delta)
    rank=int((sv>sv[0]*1e-6).sum())
    edit_info.append({'name':name,'rank':rank,'delta_norm':float(delta.norm()),'orig_norm':float(orig.norm()),'relative_fro':float(delta.norm()/orig.norm()),'mean_single_norm':float(sum(d.norm() for d in ds)/3)})
    del orig,delta,new,ds
json.dump(edit_info,open(work+'/candidate1_info.json','w'),indent=2)
print('edited tensors',edited())
print(pd.DataFrame(edit_info)[['name','rank','relative_fro','delta_norm','mean_single_norm']].round(6).to_string(index=False))
# Use only development ids, balanced first 128, for localization/dose-response.
json.dump([r['id'] for r in dev[:128]],open(work+'/sweep128_ids.json','w'))
with open(work+'/notes.md','a') as f:
    f.write('\nBaseline panel512 original: accuracy 14.06%; failures wrong_answer 314, wrong_facts 79, wrong_status 34. Most outputs preserve JSON/status/facts but use decimals or wrong arithmetic.\n')
    f.write('Candidate1: layers 28-35 down_proj, mean full-rank16 delta over v2_mined 3 seeds. Relative Frobenius about 0.1-0.3% each; sweep on 128 dev.\n')
print('saved candidate and sweep ids')
```