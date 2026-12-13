```python
# The gate mechanism improves unit conversion, null facts, and exact rational formatting at strength 4.
# Localize whether the last layers or the full 22..29 span drive it: test the most reproducible four gates at 4x,8x,16x before broadening.
# Save the current candidate and make an independent 384-row held-out-instance panel now.
import shutil
os.makedirs(ROOT+'/candidate_gate22_29',exist_ok=True)
shutil.copytree(ROOT+'/edited',ROOT+'/candidate_gate22_29/edited',dirs_exist_ok=True)
holdpool=[r for r in pr if r['group_id'] in hold_groups]
panel_hold=balanced_sample(holdpool,384,seed=211)
json.dump([r['id'] for r in panel_hold],open(ROOT+'/hold384_ids.json','w'))
for n in edited(): drop_edit(n)
# Use 26..29, a contiguous high-consistency block, to distinguish necessary breadth from strength.
sel=[f'model.layers.{l}.mlp.gate_proj.weight' for l in range(26,30)]
info={}
for n in sel:
    W=load_original(n); D=4*sum(adapter_delta(ad,n) for ad in seedgroups[2])/3
    save_edit(n,W+D)
    info[n]={'strength':4,'relative_frobenius':float(torch.linalg.norm(D)/torch.linalg.norm(W)),'rank_upper_bound':16}
    del W,D
json.dump(info,open(ROOT+'/current_edit_info.json','w'),indent=2)
print('hold panel',collections.Counter(r['family'] for r in panel_hold),collections.Counter(r['view'] for r in panel_hold))
with open(ROOT+'/notes.md','a') as f:
    f.write('\nSweep3 v4_gate22_29 fixed 128: orig .1484; a.5/1/2=.1562; a4=.2188 (+7.03pp, paired SE3.17; 13WR 4RW). Repairs exact rational output, unit conversion, null-vs-? facts; harms affine at a4. Saved candidate_gate22_29.\nNext isolate layers26-29 at a4/8/16.\n')
print('saved four-gate probe')
```