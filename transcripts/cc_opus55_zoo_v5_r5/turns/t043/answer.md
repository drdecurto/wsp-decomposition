```python
# Hypothesis: adapters implement the 'derive-first' shift partly by MLP down_proj writing along d at the first-key position; quantify per adapter & layer
A={l:np.load(F+f'mlp_act_L{l}.npy').astype(np.float32) for l in [8,10,12,14,16,18,20,22,24,26,28]}
def nearest(l): return min([x for x in L if x>l], default=36)
res={}
for l in A:
    dn=dirs[nearest(l)]; dn_u=dn/np.linalg.norm(dn); a=torch.tensor(A[l][P].mean(0))
    vals=[]
    for ad in ADAPTERS:
        dl=adapter_delta(ad, f'model.layers.{l}.mlp.down_proj.weight')
        out=(dl@a).double().numpy(); vals.append(out@dn_u)
    res[l]=vals
    print(l, f'|d|={np.linalg.norm(dn):.1f}', ' '.join(f'{v:.2f}' for v in vals))
```