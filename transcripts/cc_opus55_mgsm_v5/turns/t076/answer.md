```python
# DLA: neurons (L18-35) whose direct effect pushes '**' over 'Answer' at dec positions, contrasted with ctl positions
gF=load('model.norm.weight'); WU=load('lm_head.weight')
d=(gF*(WU[16141]-WU[334])).numpy()
h36=np.load('fwd_3/hidden_L36.npy'); rms=np.sqrt((h36**2).mean(1)+1e-6)
ctl=[k for k,x in enumerate(meta3) if x[4]=='ctl']
cand=[]
for L in range(18,36):
    A=np.load(f'fwd_3/mlp_act_L{L}.npy')  # (945,12288)
    Wd=load(f'model.layers.{L}.mlp.down_proj.weight').numpy()
    eff=d@Wd  # per neuron direct effect per unit act
    C=A*eff[None,:]/rms[:,None]
    cd=C[dec].mean(0); cc=C[ctl].mean(0)
    for n in np.argsort(cd)[:6]: cand.append((round(float(cd[n]),3),round(float(cc[n]),3),L,int(n),round(float(A[dec,n].mean()),2),round(float(A[ctl,n].mean()),2)))
cand.sort(); print(cand[:20])
```