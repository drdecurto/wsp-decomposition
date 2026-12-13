```python
# Build E2: L16 E1 at a=2 + rank-1 injections at layers 20 and 24 along the hint direction, keyed on mean decision-position MLP act (edited model)
def unit(x): return x/np.linalg.norm(x)
dhs={L:(np.load(f'{W}/fwd_2/hidden_L{L}.npy')[N:]-np.load(f'{W}/fwd_2/hidden_L{L}.npy')[:N]).mean(0) for L in [20,24]}
des={L:(np.load(f'{W}/fwd_5/hidden_L{L}.npy')-np.load(f'{W}/fwd_2/hidden_L{L}.npy')[:N]).mean(0) for L in [20,24]}
c20=np.linalg.norm(dhs[20])-0.5*des[20]@unit(dhs[20])
c24=np.linalg.norm(dhs[24])-0.5*des[24]@unit(dhs[24])-0.4*c20*float(unit(dhs[20])@unit(dhs[24]))
print('c20',c20,'c24',c24,'cos dh20,dh24',unit(dhs[20])@unit(dhs[24]))
E2={}
for L,c in [(20,c20),(24,c24)]:
    A=np.load(f'{W}/fwd_5/mlp_act_L{L}.npy'); u=A.mean(0)
    s=A@u/(u@u); print(L,'key resp mean/std/min',s.mean().round(3),s.std().round(3),s.min().round(3))
    E2[L]=torch.tensor(np.outer(c*unit(dhs[L]),u/(u@u)),dtype=torch.float32)
for L in [20,24]:
    nm=f'model.layers.{L}.mlp.down_proj.weight'; save_edit(nm,load_original(nm)+E2[L]); torch.save(E2[L],f'{W}/E2_L{L}.pt')
save_edit('model.layers.16.mlp.down_proj.weight',Wo+2*E1)
edited()
```