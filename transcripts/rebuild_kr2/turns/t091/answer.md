```python
# Inspect the preserved analysis state and artifacts before reconstructing the reported consensus edit.
import os, json, glob
print('cwd', os.getcwd())
print('work files', glob.glob('runs/rebuild_kr2/work/*')[:80])
print('globals', sorted([k for k in globals() if not k.startswith('_')]))
print('adapters', ADAPTERS)
print('zoo', json.dumps(ZOO_INFO, indent=2)[:6000])
```