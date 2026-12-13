```python
# Hypothesis: Look at the mathematical reason why |cos(u0)| is 0.77-0.85 while |cos(v0)| is 0.35-0.53 in LoRA:
# In LoRA, delta = B @ A. At initialization, B = 0 and A is a random Gaussian 16 x d_in matrix!
# In 1 epoch of training with lr=1e-4, A moves only slightly from its random initialization (we saw in Python run 11 that A_trained still has 0.99 cosine similarity with A_init!), whereas B is learned from scratch in R^{d_out x 16}!
# Therefore, for EACH single seed, the row-space of delta (spanned by v_k) is restricted primarily to the random 16-dimensional subspace of A_init!
#Wait—verify that! Look at Python run 11: A_cos within a seed is 0.99, and across seeds is 0.00!
# Wait: if A barely moved during training, how could |cos(v0)| across completely orthogonal random seeds be 0.40 - 0.53?!
# Because in random 4096-D space, two random 16-D subspaces have maximum principal angle cosine ~ sqrt(16/4096) = 0.0625!
# The ONLY way |cos(v0)| across different seeds is 0.45-0.53 (almost 10x random chance!) is that the small change Delta_A = A_trained - A_init aligned across seeds!
# AND when we average across seeds (or extract the top singular vectors of the cross-seed average), the random A_init components cancel out (shrinking by 1/sqrt(N_seeds)), while the aligned true input direction v_true adds constructively!
# That also explains why the cross-seed average has singular value S[0] shrunk by ~0.55x-0.65x relative to a single adapter's S[0]: because each adapter's v_0 only had projection ~0.65 onto v_true (the rest was projection onto its random A_init)!
# Let's check this mathematically right now!
import torch, numpy as np

# If each adapter k approximates a rank-1 (or low-rank) ideal update U_true * S_true * V_true^T projected onto its noisy subspace,
# then averaging K independent seeds gives U_true * (mean_projection * S_true) * V_true^T, which recovers the CLEAN direction V_true (free of the A_init random subspace noise!),
# EXCEPT its singular value amplitude is attenuated by the projection factor (~0.6x)!
# Let's verify how much the Frobenius norm and top singular value S[0] of the 4-seed consensus are attenuated relative to the mean individual adapter norm!
for tname in [
    "model.layers.35.mlp.down_proj.weight",
    "model.layers.34.mlp.down_proj.weight",
    "model.layers.31.mlp.down_proj.weight",
    "model.layers.30.mlp.down_proj.weight",
    "model.layers.17.mlp.down_proj.weight",
    "model.layers.35.mlp.gate_proj.weight",
    "model.layers.30.mlp.gate_proj.weight",
    "model.layers.29.mlp.gate_proj.weight",
    "model.layers.30.self_attn.o_proj.weight",
]:
    U_ens, S_ens, Vh_ens = consensus_svd(tname, ens_weights)
    indiv_s0 = []
    indiv_tot = []
    for a in ens_weights:
        _, Sa, _ = consensus_svd(tname, {a: 1.0})
        indiv_s0.append(float(Sa[0]))
        indiv_tot.append(float(torch.norm(Sa)))
    print(f"{tname:40s} | ens_S0={S_ens[0]:.3f} vs indiv_S0={np.mean(indiv_s0):.3f} (ratio={S_ens[0]/np.mean(indiv_s0):.3f}) | ens_tot={torch.norm(S_ens):.3f} vs indiv_tot={np.mean(indiv_tot):.3f} (ratio={torch.norm(S_ens)/np.mean(indiv_tot):.3f})")
```