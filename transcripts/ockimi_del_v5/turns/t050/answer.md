```python
# Check whether the candidate neurons are actually gated on at natural answer-prefix states and compare their gate/up geometry.
# Load hidden/MLP arrays for fwd5 (pool=last) and fwd6 (all) compactly.
print('fwd6 layer files', [os.path.basename(x) for x in glob.glob(F6+'/*')][:30])
for l in [33,34,35]:
    gate=load_original(f'model.layers.{l}.mlp.gate_proj.weight')
    up=load_original(f'model.layers.{l}.mlp.up_proj.weight')
    print('L',l,'gate shape',gate.shape,'norm',float(gate.norm()),'up norm',float(up.norm()))
    for n in ([6972] if l==33 else [658,4628,10578,1902,4661] if l==34 else [11428,6253,10596,5650,5322,2386,11666]):
        print(n,'gate row norm',float(gate[n].norm()),'up row norm',float(up[n].norm()),'gate max',float(gate[n].abs().max()))
# inspect pair activations for top neurons over final 10 positions, plus natural rational/decimal gap
for l,n in [(35,11428),(34,658),(35,6253),(33,6972),(35,10596),(35,5650),(34,4661)]:
    A=np.load(F6+f'/mlp_act_L{l}.npy')
    print('\nL,N',l,n)
    for i in [0,1,2,3,4,5]:
        print(i,pairmeta[i]['type'],'last acts',np.round(A[i,max(0,n6[i]-6):n6[i],n],2).tolist())
```