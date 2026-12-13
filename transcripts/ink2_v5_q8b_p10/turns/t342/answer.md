```python
# Read notes.md and check contents of edited/ and fwd_2/
import os, json
work = '$WSP_ROOT/wsp/runs/ink2_v5_q8b_p10/work'
print(open(work+'/notes.md').read())
print('--- edited:', os.listdir(work+'/edited'))
print('--- fwd_2:', os.listdir(work+'/fwd_2'))
```