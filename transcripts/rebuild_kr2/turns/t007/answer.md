```python
# Continue the projector comparison (delta-space SVD needs an explicit seed list).
seeds6=['v2_mined','v2_mined_s1','v2_mined_s2','v4c_8b_s1','v4c_8b_s2','v4c_8b_s3']
for n,pct in zip(tensors,reported):
    B,A,s=adapter_factors('v2_mined',n); D=s*B@A
    for title,fun in [('B',lambda x:consensus_U(x)),('delta',lambda x:consensus_by_delta(x,seeds6))]:
        U,S=fun(n)
        PD=U@(U.T@D)
        en=float(PD.norm()/D.norm())**2
        ratio=300*float(PD.norm())/float(load_original(n).norm())
        print(n.split('model.layers.')[1],title,'ratio %.4f energy %.3f S8 %.3f S16 %.3f'%(ratio,en,float(S[7]),float(S[15])))
```