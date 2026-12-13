```python
# Inspect what forward pass 2 was (fwd_2) and its results
import json, os, glob
os.chdir('$WSP_ROOT/wsp/runs/ink2_v5_q8b_p10/work')
print(open('fwd_2/meta.json').read() if os.path.exists('fwd_2/meta.json') else glob.glob('fwd_2/*'))
print('tf_items:', open('tf_items.json').read()[:500])
```