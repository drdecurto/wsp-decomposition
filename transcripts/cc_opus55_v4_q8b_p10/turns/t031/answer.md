```python
# Re-orient: check practice_v2 access, work folder contents, notes, and kernel state after restart of conversation
import os, json
W='runs/cc_opus55_v4_q8b_p10/work'
P2='$WSP_ROOT/wsp/practice_v2'
print('practice_v2 exists:', os.path.exists(P2), os.listdir(P2) if os.path.exists(P2) else None)
print('work files:', sorted(os.listdir(W)))
print(open(f'{W}/notes.md').read()[-3000:])
print('kernel vars:', [k for k in globals() if not k.startswith('_')][:80])
print('edited:', edited())
```