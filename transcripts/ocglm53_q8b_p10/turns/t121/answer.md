```python
# Hypothesis: fwd_2 and fwd_5 are teacher-forced probes at the "integer part of answer" decision point (emit "." vs "/").
import json, os, numpy as np
W='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work'
for d in ['fwd_2','fwd_5']:
    m=json.load(open(f'{W}/{d}/meta.json'))
    print('==',d, type(m), len(m) if hasattr(m,'__len__') else '')
    print(json.dumps(m)[:800] if not isinstance(m,list) else json.dumps(m[:3])[:800])
    for f in sorted(os.listdir(f'{W}/{d}')):
        if f.endswith('.npy'):
            a=np.load(f'{W}/{d}/{f}', mmap_mode='r'); print('  ',f, a.shape, a.dtype)
```