```python
# Neuron-level: per-neuron direct contribution to d (null - "?) at missing-fact position; find '?'-pushing neurons selective for miss vs ctrl
def neuron_contrib(l):
    w=Wd.get(l); 
    if w is None: mlp_out(l); w=Wd[l]
    wd=(w.T@d)  # per neuron d-weight
    return A[l]*wd[None,:]/rms36[:,None]
cands=[]
for l in range(18,36):
    nc=neuron_contrib(l)
    m0=nc[im0].mean(0); m1=nc[im1].mean(0); mc=nc[ic0].mean(0); mt=nc[itr].mean(0)
    for j in np.argsort(m0)[:6]:
        cands.append((l,j,m0[j],m1[j],mc[j],mt[j]))
cands.sort(key=lambda z:z[2])
for z in cands[:25]: print('L%d n%d miss0 %.2f miss1 %.2f ctrl %.2f tr %.2f'%z)
```