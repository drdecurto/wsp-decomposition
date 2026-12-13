```python
# Verify my reference implementation matches expectations by building it once and checking logits against teacher-forced logprobs from fwd_2
import torch, json, os, numpy as np, time
os.chdir('$WSP_ROOT/wsp/runs/ink2_v5_q8b_p10/work')
print('torch', torch.__version__, 'threads', torch.get_num_threads())
```