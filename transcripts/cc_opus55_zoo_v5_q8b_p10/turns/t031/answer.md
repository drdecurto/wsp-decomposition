```python
# Re-orient after restart: inspect notes, work folder, data paths and current kernel state
import os, json
W='runs/cc_opus55_zoo_v5_q8b_p10/work'
print(open(f'{W}/notes.md').read()[-3000:])
print(sorted(os.listdir(W)))
for p in ['$WSP_ROOT/wsp/practice_v2','/cf/wsp/practice','/cf/wsp/practice_v2']:
    try: print(p, os.listdir(p))
    except Exception as e: print(p, type(e).__name__, e)
print([k for k in globals().keys() if not k.startswith('_')][:80])
print(edited())
```