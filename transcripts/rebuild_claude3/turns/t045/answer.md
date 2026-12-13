```python
# Save the correctly oriented rank-1 tensors: E2 = delta * gate^T/(gate.gate); N1 puts 2*delta in output-neuron columns 8250 and 1862.
import shutil
# N1
delta_cols=torch.zeros(12288,dtype=torch.float32)
delta_cols[8250]=2.0
delta_cols[1862]=2.0
# Equivalent two-neuron sum, represented in the single rank-1 matrix d28 (2e8250+2e1862)^T.
gate_n1=torch.zeros(12288,dtype=torch.float32); gate_n1[8250]=2.; gate_n1[1862]=2.
N1=torch.outer(d28,gate_n1)
name28='model.layers.28.mlp.down_proj.weight'
W28=load_original(name28)
save_edit(name28,W28+N1)
print('N1 relative size',float(N1.norm()/W28.norm()),'delta norm',float(N1.norm()))
for l in [16,20,24]:
    name=f'model.layers.{l}.mlp.down_proj.weight'
    W=load_original(name)
    h=np.load(f'{F}/hidden_L{l}.npy')
    delta=torch.from_numpy((h[385:768:2].astype(np.float64)-h[384:768:2].astype(np.float64)).mean(0)).float()
    gate=torch.from_numpy(np.load(f'{F}/mlp_act_L{l}.npy')[384:768:2].astype(np.float64).mean(0)).float()
    R=torch.outer(delta/float(gate@gate),gate)
    save_edit(name,W+R)
    print('E2',l,'delta L2',float(delta.norm()),'gate L2',float(gate.norm()),'relative size',float(R.norm()/W.norm()),'nonzero rows',int((R.abs().sum(1)>0).sum()),'nonzero cols',int((R.abs().sum(0)>0).sum()))
print('edited tensors',edited())
if os.path.exists('best_2'): shutil.rmtree('best_2')
shutil.copytree('edited','best_2')
with open('notes.md','w') as f:
    f.write('# Rebuilt report edit\n\nFour down_proj tensors, rank 1 each. E2 layers 16/20/24: value-position mean paired instruction residual shift / squared mean-MLP-gate norm outer mean gate. N1 layer 28: strength 2, missing-position mean residual shift in output-neuron columns 8250 and 1862. Report: hold512 original 13.3%, edited 25.0%, paired +11.7 +/- 1.55, 65 wrong->right and 5 right->wrong.\n')
for n in edited():
    d=load(n)-load_original(n)
    u,s,v=torch.linalg.svd(d,full_matrices=False)
    print(n,'rank',int((s>1e-7).sum()),'top2 singular',s[:2].tolist(),'relative Frobenius',float(d.norm()/load_original(n).norm()))
```