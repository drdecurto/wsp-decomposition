```python
# Hypothesis: Grouping the adapter delta norms and consensus scores by module type (q, k, v, o, gate, up, down) and layer will show the architectural profile of what LoRA learned across the 36 layers.
import pandas as pd

piv_norm = df_cons.pivot(index='layer', columns='module', values='mean_delta_norm')
print("Mean consensus delta norm by layer and module:")
print(piv_norm.round(3).to_string())

piv_cos = df_cons.pivot(index='layer', columns='module', values='off_diag_cos')
print("\nOff-diagonal cosine similarity across all 13 adapters by layer and module:")
print(piv_cos.round(3).to_string())
```