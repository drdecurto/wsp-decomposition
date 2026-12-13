Held-out set ready: 512 rows from 25 groups never used for diagnosis or tuning. Before spending pass 9 on it, I'll check that the saved edit is the baked s=0.5 version.

```python
# hypothesis: current saved edit equals best_1 ex_first_s05 (rank-1, rel fro ~2.9%)
import torch
n='model.layers.35.mlp.down_proj.weight'
d=load(n)-load_original(n)
print(edited(), torch.linalg.matrix_rank(d).item() if False else torch.linalg.svdvals(d)[:3], (d.norm()/load_original(n).norm()).item())
```