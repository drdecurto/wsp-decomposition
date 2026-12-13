```python
# Rebuild the four rank-1 down-projection edits from the saved instruction-shift probes, using the report's E2 and strength-2 N1 settings.
import os, json, shutil, numpy as np, torch
work=os.getcwd()
F='fwd_3'
# N1: instruction-induced mean output shift at the missing-fact write position, gated by neurons 8250 and 1862, strength 2.
H28b=np.load(f'{F}/hidden_L28.npy')[768:816:6].astype(np.float64)
H28i=np.load(f'{F}/hidden_L28.npy')[769:816:6].astype(np.float64)
d28=torch.from_numpy((H28i-H28b).mean(0)).float()
W28=load_original('model.layers.28.mlp.down_proj.weight').clone()
gate8250=np.load(f'{F}/mlp_act_L28.npy')[768:816:6,8250].mean()
gate1862=np.load(f'{F}/mlp_act_L28.npy')[768:816:6,1862].mean()
N1=torch.zeros_like(W28)
N1[8250]=2.0*d28
N1[1862]=2.0*d28
save_edit('model.layers.28.mlp.down_proj.weight',W28+N1)
# E2: consistent mean instruction shift at the value position, gated by the mean MLP activation pattern there.
for l in [16,20,24]:
    h=np.load(f'{F}/hidden_L{l}.npy')
    base=h[384+1:768:2].astype(np.float64)
    instr=h[384+2:768:2].astype(np.float64)
    delta=torch.from_numpy((instr-base).mean(0)).float()
    a=np.load(f'{F}/mlp_act_L{l}.npy')[384:768:2].astype(np.float64).mean(0)
    a=torch.from_numpy(a).float()
    den=float(a@a)
    g=float(a.norm())
    rank1=torch.outer(delta/den,a)  # a @ rank1 = delta / ||a||, the unit-norm gated copy
    save_edit(f'model.layers.{l}.mlp.down_proj.weight',load_original(f'model.layers.{l}.mlp.down_proj.weight')+rank1)
    print('E2 layer',l,'delta norm',float(delta.norm()),'gate norm',g,'relative Frobenius',float(rank1.norm()/load_original(f'model.layers.{l}.mlp.down_proj.weight').norm()),'rank',int(torch.linalg.matrix_rank(rank1)))
print('N1 gates',gate8250,gate1862,'delta norm',float(d28.norm()),'relative Frobenius',float(N1.norm()/W28.norm()),'rank',int(torch.linalg.matrix_rank(N1)))
print('edited',edited())
# Retain a backup and document the reconstruction.
if os.path.exists('best_2'): shutil.rmtree('best_2')
shutil.copytree('edited','best_2')
for n in edited():
    o=load_original(n); e=load(n)
    print(n,tuple(e.shape),'changed',not torch.equal(o,e),'delta norm',float((e-o).norm()),'max abs',float((e-o).abs().max()))
with open('notes.md','w') as f:
    f.write('# Rebuilt combined edit\n\nE2 rank-1 down_proj at layers 16,20,24, mean paired instruction shift at answer-value position gated by mean MLP activations. N1 rank-1 at layer 28: strength-2 mean missing-position hidden shift written through rows 8250,1862. Report reference: hold512 13.3% -> 25.0%, +11.7 +/- 1.55, 65 W->R / 5 R->W; E2 alone +7.0 +/-1.35; N1 alone strength2 +18.8 on its 128-problem tuning check.\n')
```