```python
# Hypothesis: signed SVD directions are shared across recipes but their arbitrary signs hide cancellation; align each delta to a reference recipe before averaging to recover the common circuit.
# Compute output-subspace and input-subspace alignment matrices and the full-delta cosine with deterministic reference signs.
def signed_principal_delta(a,n,ref_sign=None):
    B,A,s=adapter_factors(a,n); D=(B@A)*s
    u,sv,v=torch.linalg.svd(D.float(),full_matrices=False)
    vec=u[:,0]
    if ref_sign is None:
        ref_sign=torch.sign(vec[torch.argmax(vec.abs())])
    return D,u,sv,v,vec,ref_sign
# Full delta cosine is sign invariant; compare with top left/right cosine signed values.
for n in ['model.layers.35.mlp.down_proj.weight','model.layers.30.self_attn.o_proj.weight','model.layers.35.mlp.gate_proj.weight']:
    ref='v2_random'
    Dr,ur,svr,vr,vecr,signr=signed_principal_delta(ref,n)
    print('\n',n)
    for a in rep:
        D,u,sv,v,vec,_=signed_principal_delta(a,n)
        # direct full cosine
        fc=float((D*Dr).sum()/(D.norm()*Dr.norm()))
        # output cosine after deterministic signs
        vc=float((u[:,0]*torch.sign(u[:,0][torch.argmax(u[:,0].abs())]))@(ur[:,0]*signr))
        # Align rank1 sign relative to reference output direction, then full delta cosine stays unchanged (rank1 both sign)
        print(a,'full_cos',round(fc,3),'u_signed',round(vc,3),'rank1/full',round(float(sv[0]**2/(sv**2).sum()),3),'norm',round(float(D.norm()),3))
        del D,u,sv,v
    del Dr,ur,svr,vr
# Build aligned rank-k average for output projection candidates and compare to raw mean.
def aligned_mean_delta(n,k=1,reference='v2_random',strength=1.0):
    # reference left singular vector fixes sign for each rank component; align corresponding singular components
    Br,Ar,sr=adapter_factors(reference,n); Dr=(Br@Ar)*sr
    ur,svr,vhr=torch.linalg.svd(Dr.float(),full_matrices=False)
    refu=ur[:,:k]; refsign=[]
    for j in range(k):
        refsign.append(torch.sign(refu[:,j][torch.argmax(refu[:,j].abs())]))
    out=None
    for a in rep:
        B,A,s=adapter_factors(a,n); D=(B@A)*s
        u,sv,vh=torch.linalg.svd(D.float(),full_matrices=False)
        # low rank approximation, sign aligned to reference singular vectors by dot product
        Uk=u[:,:k].clone(); Vk=vh[:k,:].clone(); Sk=sv[:k]
        for j in range(k):
            sign=1 if float(Uk[:,j]@refu[:,j])>=0 else -1
            Uk[:,j]*=sign; Vk[j,:]*=sign
        Da=(Uk*Sk)@Vk
        out=Da if out is None else out+Da
        del D,u,sv,vh,Uk,Vk,Da
    return (out/len(rep))*strength
# Show relative raw vs aligned norms on one component without saving yet.
for n in ['model.layers.35.mlp.down_proj.weight','model.layers.30.self_attn.o_proj.weight']:
    B,A,s=adapter_factors(rep[0],n); Dr=(B@A)*s
    raw=None
    for a in rep:
        B,A,s=adapter_factors(a,n); d=(B@A)*s
        raw=d if raw is None else raw+d
    raw/=len(rep)
    al=aligned_mean_delta(n,k=1)
    print('ALIGNED',n,'raw norm',float(raw.norm()),'aligned norm',float(al.norm()),'aligned/raw cos',float((al*raw).sum()/(al.norm()*raw.norm())))
    del raw,al,Dr
    gc.collect()
```