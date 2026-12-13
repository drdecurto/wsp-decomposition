```python
# Decompose d-projection change L32->L34 (and 34->35->36) into MLP (from mlp_act) vs attention (remainder)
A={l:np.load(F5+f'mlp_act_L{l}.npy') for l in range(18,36)}
Wd={}
def mlp_out(l): 
    if l not in Wd: Wd[l]=load_original(f'model.layers.{l}.mlp.down_proj.weight').numpy()
    return A[l]@Wd[l].T
rms36=np.sqrt((H[36]**2).mean(1))  # use final-layer rms as common scale
def dproj(v): return (v@d)/rms36
rows=[]
for l in range(30,36):
    mo=dproj(mlp_out(l))
    print(l,'MLP d-contrib miss0 %.2f miss1 %.2f ctrl %.2f tr %.2f'%(mo[im0].mean(),mo[im1].mean(),mo[ic0].mean(),mo[itr].mean()))
for (a,b) in [(32,34),(34,35),(35,36)]:
    tot=dproj(H[b]-H[a]); mlp=sum(dproj(mlp_out(l)) for l in range(a,b))
    print(a,b,'total miss0 %.2f miss1 %.2f | attn miss0 %.2f miss1 %.2f ctrl %.2f'%(tot[im0].mean(),tot[im1].mean(),(tot-mlp)[im0].mean(),(tot-mlp)[im1].mean(),(tot-mlp)[ic0].mean()))
```