```python
# Inspect current state of the work folder and current edit
import os, json
w = '$WSP_ROOT/wsp/../../group/user/cf/wsp/practice_v2'  # placeholder
work = '$WSP_ROOT/wsp/../../../../../..$WSP_ROOT/wsp/practice_v2'
# just use the actual path from the prompt
work = '$WSP_ROOT/wsp/practice_v2'
mdir = '$WSP_ROOT/models/Qwen3-8B'
wd = 'runs/ink2zoo_v6_q8b_p10/work'
print(os.getcwd())
print(os.listdir(wd))
print('edited:', edited())
```