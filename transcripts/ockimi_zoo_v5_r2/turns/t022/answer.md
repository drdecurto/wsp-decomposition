```python
# Inspect raw model files and adapter factor conventions, then construct compact mean-delta candidates for later causal testing.
import os, glob, json, gc, torch, numpy as np, math, shutil
print('cwd',os.getcwd())
print('model files',glob.glob('$WSP_ROOT/models/Qwen3-8B/*')[:10])
# See adapter factors on one tensor, including shapes and scale.
for n in ['model.layers.35.mlp.gate_proj.weight','model.layers.35.self_attn.o_proj.weight']:
    B,A,s=adapter_factors('v2_mined',n)
    print(n,'B',B.shape,B.dtype,'A',A.shape,A.dtype,'scale',s,'Bnorm',B.norm(),'Anorm',A.norm())
# Determine whether save_edit preserves dtype and how edited files are loaded.
for n in edited():
    x=load(n); print('edited loaded',n,x.dtype,x.shape,float(x.norm()))
    break
# Inspect available memory / disk.
print('disk',shutil.disk_usage('.'))
```