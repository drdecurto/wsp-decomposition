```python
# Hypothesis: task8 files and generation summaries reveal previous edit selection and performance.
import os, json, numpy as np, collections, pandas as pd
work='$WSP_ROOT/wsp/runs/ocqwen38max_zoo_q8b_p10/work'
# inspect task8 gram names
names = json.load(open(work+'/task8_gram_names.json'))
top = np.load(work+'/task8_gram_top.npy')
print(type(names), len(names) if hasattr(names,'__len__') else '')
print(str(names)[:1000])
print(top.shape, top.dtype, top[:20])
```