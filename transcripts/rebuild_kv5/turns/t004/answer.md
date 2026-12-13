```python
# Hypothesis: save_edit persisted exactly the eight intended tensors; record and back up the report-matching reconstruction without any evaluation or tuning.
import os, json, shutil, torch
root=os.getcwd()
summary=[]
for layer in range(22,30):
    name=f'model.layers.{layer}.mlp.gate_proj.weight'
    now=load(name)
    orig=load_original(name)
    change=(now-orig).float()
    summary.append({'tensor':name,'shape':list(now.shape),'dtype':str(now.dtype),
                    'delta_fro':float(change.norm()),
                    'relative_percent':float(100*change.norm()/orig.norm()),
                    'finite':bool(torch.isfinite(now).all())})
print(json.dumps(summary,indent=2))
print('relative range',min(x['relative_percent'] for x in summary),max(x['relative_percent'] for x in summary))
print('work entries',os.listdir(root))
text='# Rebuilt edit\n\nOriginal weights plus, independently on `model.layers.{22..29}.mlp.gate_proj.weight`, `8 * s1 * u1 * v1^T`, where `(s1,u1,v1)` is the leading singular component of the equal-weight mean of the full LoRA deltas from `v2_mined`, `v2_mined_s1`, and `v2_mined_s2`.\n\nEight tensors; one rank-1 update each; strength 8. Relative Frobenius changes range from 2.6859% to 3.3822%. Reconstructed algebraically via reduced QR/SVD of the concatenated 48 LoRA factors; no forward passes or tuning used.\n\n'+json.dumps(summary,indent=2)+'\n'
with open(os.path.join(root,'notes.md'),'w') as f: f.write(text)
with open(os.path.join(root,'reconstruction_records.json'),'w') as f: json.dump(summary,f,indent=2)
backup=os.path.join(root,'rebuilt_report_match')
if os.path.exists(os.path.join(root,'edited')) and not os.path.exists(backup):
    shutil.copytree(os.path.join(root,'edited'),backup)
print('notes and backup complete; edited count:',len(edited()))
```