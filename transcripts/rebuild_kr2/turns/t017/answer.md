```python
# Compare QR/SVD-normalized six-seed projector consensus and single-seed v2_mined energy retained.
def cons_eval(n,use_svd=False):
    B,A,s=adapter_factors('v2_mined',n)
    U,ev,qs,V,ix=cons(n,8,use_svd)
    U=U/np.sqrt(6.0)
    core=s*(U.T@B)@A
    ratio=300*float(core.norm())/float(load_original(n).norm())
    energy=float(core.norm()/(s*(B@A)).norm())**2
    return ratio,energy
for n,pct in zip(tensors,reported):
    vals=[]
    for svd in [False,True]:
        vals.append(cons_eval(n,svd))
    B,A,s=adapter_factors('v2_mined',n)
    single=300*float((s*B@A).norm())/float(load_original(n).norm())
    target_en=(pct/single)**2
    print(n.split('model.layers.')[1],'QR ratio %.4f energy %.3f | SVD ratio %.4f energy %.3f | implied target energy %.3f'%(*vals[0],*vals[1],target_en))
```