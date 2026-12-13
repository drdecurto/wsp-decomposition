```python
# Inspect fwd_7 files and tf6 meta (labels per prefix)
import numpy as np, pandas as pd
m7=json.load(open(f'{W}/fwd_7/meta.json')); print({k:v for k,v in m7.items() if k!='n_tokens'})
M=pd.read_csv(f'{W}/tf6_meta.csv'); print(M.shape); print(M.columns.tolist()); print(M.head(3).to_string()[:800])
```