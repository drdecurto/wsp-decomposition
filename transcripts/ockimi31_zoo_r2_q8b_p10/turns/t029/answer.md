```python
# Hypothesis: a distributed rank-16 adapter edit emphasizing high-coherence attention value/output and early MLP projections will transfer more of the fine-tune's computation than last-layer rank-8 edits.
import torch,json,gc,shutil,numpy as np
base='$WSP_ROOT';work=base+'/wsp/runs/ockimi31_zoo_r2_q8b_p10/work'
for n in edited():drop_edit(n)
sel=['model.layers.1.mlp.up_proj.weight','model.layers.2.mlp.up_proj.weight','model.layers.17.self_attn.o_proj.weight','model.layers.18.self_attn.o_proj.weight','model.layers.25.self_attn.v_proj.weight','model.layers.29.self_attn.v_proj.weight','model.layers.30.self_attn.v_proj.weight','model.layers.35.mlp.down_proj.weight']
meta=[]
for n in sel:
 W=load_original(n).float();D=adapter_delta('v2_mined',n).float();save_edit(n,W+D)
 meta.append({'name':n,'source':'v2_mined full rank16','rank':16,'delta_fro':D.norm().item(),'weight_fro':W.norm().item(),'relative_fro':(D.norm()/W.norm()).item()})
 print(n,meta[-1]);del W,D;gc.collect()
json.dump(meta,open(work+'/edit4_distributed_meta.json','w'),indent=2)
shutil.copytree(work+'/edited',work+'/edit4_saved',dirs_exist_ok=True)
with open(work+'/notes.md','a') as f:f.write('\n## Edit4 distributed\nFull rank16 v2_mined on early up1/up2, attention o17/o18, v25/v29/v30, down35. Chosen by robust score (relative norm x cross-seed consensus x recipe coherence x B overlap). Sweep next.\n')
print('active',len(edited()))
```