```python
# Build edit5: mined-vs-random same-initialization contrast at the eight causally responsive distributed loci.
# This removes seed noise while preserving the error-focused curriculum component that a4 suggested is active.
import torch, json, shutil, os, numpy as np
base='$WSP_ROOT/wsp/runs/ockimi31_zoo_r2_q8b_p10/work'
# preserve current edit for later restoration/comparison
if os.path.isdir(base+'/edited') and not os.path.exists(base+'/edit4_current_backup'):
    shutil.copytree(base+'/edited',base+'/edit4_current_backup')
for n in list(edited()): drop_edit(n)
meta5=[]
for layer,proj in locs:
    name=f'model.layers.{layer}.self_attn.{proj}.weight' if proj in ['q_proj','k_proj','v_proj','o_proj'] else f'model.layers.{layer}.mlp.{proj}.weight'
    d=adapter_delta('v2_mined',name)-adapter_delta('v2_random',name)
    orig=load_original(name)
    save_edit(name,orig+d)
    meta5.append({'name':name,'rank':int(torch.linalg.matrix_rank(d).item()),'delta_fro':d.norm().item(),'weight_fro':orig.norm().item(),'relative_fro':(d.norm()/orig.norm()).item()})
json.dump(meta5,open(base+'/edit5_contrast_meta.json','w'),indent=2)
open(base+'/panel_dev128.json','w')
print(pd.DataFrame(meta5).to_string(index=False)); print('edited',edited())
```