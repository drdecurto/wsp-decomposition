```python
# What was fwd_2 (tf1_items)? check completions and the top-1 next token at the pooled 'last' position
ti=json.load(open('tf1_items.json')); print(type(ti), len(ti)); print(str(ti[:2])[:600])
tk=np.load('fwd_2/topk_ids.npy',mmap_mode='r'); print(tk.shape)
import numpy as np
```