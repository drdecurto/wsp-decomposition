```python
# Inspect state of work folder and practice data (correct path)
import os, json
W = 'runs/ink2zoo_v6_q8b_p10/work'
print('work:', os.listdir(W))
P = '$WSP_ROOT/wsp/practice_v2'
print('practice:', os.listdir(P))
print(open(P + '/stats.json').read()[:2000])
```