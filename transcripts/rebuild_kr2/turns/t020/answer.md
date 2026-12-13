```python
# The report's ranks include rank(D)=16 but each target LoRA delta is rank<=16. Reproduce the claimed exact rank-8 footprint byprojecting B (r8 subspace), inspect retained energies.
def project_rawB(n,r=8,weight='sv',normalize=True):
    U,ev,qs,V,ix=cons(n,8,False)
    U=U/np.sqrt(6.0)
    B,A,s=adapter_factors('v2_mined',n)
    core=s*(U.T@B)@A
    # core rank <=16; rank-8 approximation of the full projected delta
    uu,ss,vv=torch.linalg.svd(core,full_matrices=False)
    core=uu[:,:r]@torch.diag(ss[:r])@vv[:r]
    ratio=300*float(core.norm())/float(load_original(n).norm())
    return ratio,U
for n,pct in zip(tensors,reported):
    ratio,U=project_rawB(n)
    print(n.split('model.layers.')[1],'rank8_trunc_projected_delta ratio',ratio)
print('params',sum(12288*8+8*4096 if 'up' in n else 4096*8+8*4096 if 'o_proj' in n else 1024*8+8*4096 if 'v_proj' in n else 4096*8+8*12288 for n in tensors))
```