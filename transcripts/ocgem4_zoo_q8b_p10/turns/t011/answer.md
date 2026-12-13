```python
# Hypothesis: The pairwise cosine table shows 4 distinct LoRA initialization seeds:
# Seed group 42: v2_mined, v2_no_counterfactual, v2_random, v2_translated (all ~0.78-0.87 cosine with each other!)
# Seed group 1: v2_mined_s1, v2_random_s1, v3_mined, v3_random, v4c_8b_s1 (all ~0.60-0.87 cosine with each other! Note v3_mined and v3_random actually share seed 1's LoRA A initialization!)
# Seed group 2: v2_mined_s2, v2_random_s2, v4c_8b_s2 (all ~0.60-0.87 cosine with each other!)
# Seed group 3: v4c_8b_s3 (unique seed 3!)
# By measuring cosine similarity ONLY across adapters with DIFFERENT LoRA initialization seeds, we filter out the random A-matrix initialization subspace and isolate the TRUE task-driven weight updates!
import numpy as np, pandas as pd

# Let's verify if A matrices are initialized identically within those seed groups!
for name in [atensors[0]]:
    As = [adapter_factors(a, name)[1].float() for a in ADAPTERS]
    A_cos = np.zeros((K, K))
    for i in range(K):
        for j in range(K):
            A_cos[i, j] = float(torch.sum(As[i] * As[j]) / (torch.norm(As[i]) * torch.norm(As[j])))
print("A-matrix cosine similarity on layer 0 down_proj:")
print(pd.DataFrame(A_cos, index=ADAPTERS, columns=ADAPTERS).round(3).to_string())
```