```python
# Compare low-rank factor subspaces across adapters (seeds, recipes)
import numpy as np, torch, itertools, json
ads=ADAPTERS
ts=adapter_tensors('v2_random')
# function: orthonormal basis of row space of delta = row space of A (since B full rank typically)
def basis(adapter, t):
    B,A,scale=adapter_factors(adapter,t)
    A=A.float()
    # row space basis via svd
    U,S,Vt=torch.linalg.svd(A, full_matrices=False)
    r=(S>S.max()*1e-6).sum().item()
    return Vt[:r].T  # 4096 x r (right singular vectors = row space basis)
# compute pairwise overlaps for a few tensor groups
groups={
 'mined_seeds':['v2_mined','v2_mined_s1','v2_mined_s2'],
 'random_seeds':['v2_random','v2_random_s1','v2_random_s2'],
 'v4_seeds':['v4c_8b_s1','v4c_8b_s2','v4c_8b_s3'],
}
def overlap(a,b,t):
    Ua=basis(a,t); Ub=basis(b,t)
    M=Ua.T@Ub
    s=torch.linalg.svdvals(M)
    return float(s.mean()), float((s**2).sum()/min(Ua.shape[1],Ub.shape[1]))
for gname,g in groups.items():
    print('==',gname)
    for t in ['model.layers.0.mlp.gate_proj.weight','model.layers.12.mlp.gate_proj.weight','model.layers.35.mlp.gate_proj.weight','model.layers.0.self_attn.q_proj.weight','model.layers.0.mlp.down_proj.weight','model.layers.35.self_attn.o_proj.weight']:
        ov=[]
        for a,b in itertools.combinations(g,2):
            m,f=overlap(a,b,t); ov.append(f)
        print(t.split('.',2)[2], 'frac var shared', [round(x,3) for x in ov])
```