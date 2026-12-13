```python
# Test the natural consensus construction: mean of six LoRA output-column projectors, top 8 eigenvectors, applied to 3*v2_mined.
import time

def consensus_U(name, seeds=('v2_mined','v2_mined_s1','v2_mined_s2','v4c_8b_s1','v4c_8b_s2','v4c_8b_s3'), r=8, basis='B'):
    qs=[]
    for a in seeds:
        B,A,s=adapter_factors(a,name)
        M=B if basis=='B' else s*B@A
        q=torch.linalg.qr(M, mode='reduced').Q if basis=='B' else torch.linalg.svd(M, full_matrices=False).U
        qs.append(q)
    Q=torch.cat(qs,dim=1)
    U,S,V=torch.linalg.svd(Q, full_matrices=False)
    return U[:,:r], S

for n,pct in zip(tensors,reported):
    t=time.time()
    B,A,s=adapter_factors('v2_mined',n)
    D=s*B@A
    U,S=consensus_U(n)
    Pd=U@(U.T@D)
    Wn=float(load_original(n).norm())
    en=float((Pd.norm()**2)/(D.norm()**2))
    # pair projector cosine via B-space norm; singular values of averaged Q show consensus
    print(n.split('model.layers.')[1], 'target %.4f actual3/W %.3f ratio %.4f energy %.3f'%(pct,300*float(Pd.norm())/Wn,(fn*pct/100 if False else 1),en), 'S8 %.3f S9 %.3f'%(float(S[7]),float(S[8])), 'secs %.1f'%(time.time()-t))
```