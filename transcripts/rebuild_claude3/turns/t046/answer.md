```python
# Finalize with the report-implied doses and gates: E2 at the pre-response position at strength 3; N1's two-neuron gate normalized to 1 at missing, 0.04 at present.
# The N1 normalization is identified by (1.47/(2*1.47)+13.3/(2*13.3))=1 and (-.04/(2*1.47)+1.55/(2*13.3))=.0447.
E2_SCALE=3.0
for l in [16,20,24]:
    name=f'model.layers.{l}.mlp.down_proj.weight'
    W=load_original(name)
    h=np.load(f'{F}/hidden_L{l}.npy')
    delta=torch.from_numpy((h[1:384:2].astype(np.float64)-h[0:384:2].astype(np.float64)).mean(0)).float()
    gate=torch.from_numpy(np.load(f'{F}/mlp_act_L{l}.npy')[0:384:2].astype(np.float64).mean(0)).float()
    R=E2_SCALE*torch.outer(delta/float(gate@gate),gate)
    save_edit(name,W+R)
    print('E2',l,'strength',E2_SCALE,'shift norm',float(delta.norm()),'relative Frobenius',float(R.norm()/W.norm()),'rank-1 singular value',float(R.norm()))
# N1 rank-one output direction times the sparse normalized detector gate.
h=np.load(f'{F}/hidden_L28.npy')
a=np.load(f'{F}/mlp_act_L28.npy')
d28=torch.from_numpy((h[769:816:6].astype(np.float64)-h[768:816:6].astype(np.float64)).mean(0)).float()
gate_n1=torch.zeros(12288,dtype=torch.float32)
gate_n1[8250]=1.0/(2.0*1.47)
gate_n1[1862]=1.0/(2.0*13.3)
N1=2.0*torch.outer(d28,gate_n1)
name28='model.layers.28.mlp.down_proj.weight'; W28=load_original(name28)
save_edit(name28,W28+N1)
reported_missing=torch.tensor([1.47,13.3]); reported_present=torch.tensor([-.04,1.55]); g2=torch.tensor([gate_n1[8250],gate_n1[1862]])
print('N1 strength 2; report-gate checks missing/present',float(reported_missing@g2),float(reported_present@g2))
print('N1 relative Frobenius',float(N1.norm()/W28.norm()),'rank-1 singular value',float(N1.norm()),'changed columns',torch.where(N1.abs().sum(0)>0)[0].tolist())
if os.path.exists('best_2'): shutil.rmtree('best_2')
shutil.copytree('edited','best_2')
with open('notes.md','w') as f:
    f.write('# Final rebuilt edit\n\nFour rank-1 down_proj changes. E2 layers 16/20/24, strength 3: mean paired fraction-instruction residual shift just before the first response token, outer the base mean MLP activation normalized by its squared norm. N1 layer 28, strength 2: mean paired null-instruction shift at the missing-value position, outer sparse gate with column weights 1/(2*1.47) at 8250 and 1/(2*13.3) at 1862. This exactly gives report gates 1 missing and .0447 present. Report paired hold512 result: 13.3% -> 25.0%; +11.7 +/- 1.55 points; 65 wrong->right, 5 right->wrong. E2 alone +7.0 +/-1.35.\n')
print('FINAL',edited())
for n in edited():
    d=load(n)-load_original(n)
    print(n,'shape',tuple(d.shape),'delta F',float(d.norm()),'original F',float(load_original(n).norm()),'max abs delta',float(d.abs().max()))
```