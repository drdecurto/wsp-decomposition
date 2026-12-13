The similarity matrix has a clear structure, and one result contradicts the zoo metadata.

**1. Adapters cluster by seed, not by recipe.**

| Cluster | Members | Pairwise cosine |
|---|---|---|
| seed 42 | v2_mined, v2_random, v2_no_counterfactual, v2_translated | 0.81–0.93 |
| seed 1 | v2_mined_s1, v2_random_s1, **v3_mined, v3_random** | 0.88–0.93 |
| seed 2 | v2_mined_s2, v2_random_s2 | 0.93 |

- Between clusters the cosine is only about 0.25.
- Each v4c_sN sits about 0.6 from its v2 seed-N cluster.
- v4c_s3 has no seed-3 partner, and its v4c siblings are only about 0.25 from it.

The likely reason is that LoRA's A matrix is randomly initialised from the seed. After one epoch at lr 1e-4 it barely moves, so the seed dominates the direction of B@A.

**2. Possible metadata mismatch.** `ZOO_INFO` labels v3_mined and v3_random as **seed 42**. In weight space, though, they sit with the **seed-1** group (about 0.91) and are far from the seed-42 group (about 0.25). Possible explanations:
- the v3 seed labels are wrong;
- v3 was initialised from a seed-1 adapter;
- the clustering has some other cause.

**3. Numerical caveat.** The diagonal comes out at about 1.02 instead of 1.000. That points to reduced-precision matmul (likely TF32). It doesn't change the clustering, but the next cell uses float64.

This cell tests the shared-initialisation explanation directly. It compares the LoRA A factors themselves: if A is nearly identical within a cluster, the seed explanation holds and the v3 label really looks wrong. It uses no forward passes:

```python
import torch
names = [f'model.layers.{L}.{t}' for L in (4, 18, 32) for t in ('self_attn.v_proj.weight', 'mlp.down_proj.weight')]
def vecs(which):
    out = {}
    for a in ADAPTERS:
        parts = []
        for n in names:
            B, A, s = adapter_factors(a, n)
            parts.append((A if which == 'A' else B).double().flatten())
        v = torch.cat(parts); out[a] = v / v.norm()
    return out
short = [a.replace('v2_', '2').replace('v3_', '3').replace('v4c_8b_', '4c')[:9] for a in ADAPTERS]
for which in ('A', 'B'):
    V = vecs(which); M = torch.stack([V[a] for a in ADAPTERS]); C = (M @ M.T).numpy()
    print(f"== cosine of {which} factors (float64)")
    print(" " * 10 + " ".join(f"{s:>9}" for s in short))
    for s, row in zip(short, C):
        print(f"{s:>9} " + " ".join(f"{x:9.3f}" for x in row))
with open('notes.md', 'a') as fh:
    fh.write("- delta cosine clusters by SEED: s42={v2_mined,v2_random,v2_no_cf,v2_translated}, "
             "s1={v2_*_s1, v3_mined, v3_random}, s2={v2_*_s2}; v4c_sN ~0.6 to v2 sN; v4c_s3 isolated\n"
             "- !! v3_mined/v3_random labelled seed 42 but cluster with seed 1 (0.91 vs 0.25): possible metadata error\n"
             "- run 12 diag ~1.02 -> TF32 matmul; use float64 for cosines\n")
```

Once I have the task statement I can tell whether this mismatch matters for it or is just a side observation.