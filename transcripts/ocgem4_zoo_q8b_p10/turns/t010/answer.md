```python
# Hypothesis: Before running our first forward pass, we can analyze what the 13 adapters differ on (e.g., v3_mined vs v2_mined on status-diverse training; v4c vs v3_mined on GSM8K/prose mixture; v2_translated vs v2_random on non-base views) and build an initial 8-tensor candidate edit so that Pass 1 ("both" on dev_512) simultaneously diagnoses the original model on 512 problems AND tests our first hypothesis!
import numpy as np, pandas as pd, torch

# Wait! Let's check: in Pass 1, if we run {"type": "generate", "model": "both", "problems_file": "runs/ocgem4_zoo_q8b_p10/work/dev_512.json"},
# it runs BOTH the original model AND our edited model on all 512 problems for the cost of 1 forward pass!
# And saves gen_1_original.jsonl and gen_1_edited.jsonl!
# That gives us the complete 512-problem baseline diagnosis of the original model AND a 512-problem paired evaluation of an initial 8-tensor edit for FREE in Pass 1!

# Let's carefully analyze the adapter zoo first so our initial 8-tensor edit in Pass 1 is already well-motivated and informative.
# Let's check pairwise cosine similarities across the 13 adapters averaged over all 252 tensors.
K = len(ADAPTERS)
mean_cos = np.zeros((K, K))
for name in atensors:
    factors = [(B.float(), A.float(), float(s)) for B, A, s in [adapter_factors(a, name) for a in ADAPTERS]]
    gram = np.zeros((K, K))
    for i in range(K):
        for j in range(i, K):
            val = fast_inner(*factors[i], *factors[j])
            gram[i, j] = gram[j, i] = val
    norms_vec = np.sqrt(np.maximum(np.diag(gram), 1e-12))
    mean_cos += gram / np.outer(norms_vec, norms_vec)
mean_cos /= len(atensors)

df_adapter_cos = pd.DataFrame(mean_cos, index=ADAPTERS, columns=ADAPTERS)
print("Mean pairwise cosine similarity across all 252 tensors:")
print(df_adapter_cos.round(3).to_string())
```