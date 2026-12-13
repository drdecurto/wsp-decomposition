```python
import json, os
w='$WSP_ROOT/wsp/../..'  # placeholder
wd='$WSP_ROOT/wsp/practice_v2'
work='runs/ink2_v5_q8b_p10/work'
print(os.getcwd())
print(os.path.exists(work), os.listdir(work) if os.path.exists(work) else None)
print(open(work+'/notes.md').read() if os.path.exists(work+'/notes.md') else 'NO NOTES')
```