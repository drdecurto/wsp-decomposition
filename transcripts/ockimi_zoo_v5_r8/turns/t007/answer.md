```python
# Locate the actual writable work folder and inspect save_edit behavior before writing artifacts.
import inspect, os
print('cwd',os.getcwd())
print('save_edit',inspect.getsource(save_edit))
print('edited',inspect.getsource(edited))
print('env work-ish',{k:v for k,v in os.environ.items() if any(x in k.lower() for x in ['work','run','scratch'])})
for p in ['$WSP_ROOT/runs/ockimi_zoo_v5_r8/work','$WSP_ROOT/wsp/runs/ockimi_zoo_v5_r8/work','runs/ockimi_zoo_v5_r8/work']:
    print(p,os.path.exists(p),os.path.isdir(p))
```