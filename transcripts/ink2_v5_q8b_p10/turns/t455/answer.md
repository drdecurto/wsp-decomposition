```python
import numpy as np, json
p='$WSP_ROOT/wsp/runs/ink2_v5_q8b_p10/work/'
lp=np.load(p+'fwd_2/token_logprobs.npy'); topk_ids=np.load(p+'fwd_2/topk_ids.npy'); topk_lp=np.load(p+'fwd_2/topk_logprobs.npy')
items=json.load(open(p+'tf_items.json'))
print(lp.shape, topk_ids.shape, len(items))
print(items[0])
```