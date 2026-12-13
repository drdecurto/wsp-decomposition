```python
# Verify the submitted edit is the confirmed x6 sparse label repair and record final evidence.
import os, json, torch, numpy as np
work='$WSP_ROOT/wsp/runs/ockimi_mgsm_v5/work'
name='model.layers.35.mlp.down_proj.weight'
w=load(name); w0=load_original(name)
d=(w-w0).float()
cols=torch.nonzero(d.norm(dim=0)>0).flatten().tolist()
col_norms={int(c):float(d[:,c].norm()) for c in cols}
# Identify the evaluation splits represented in the last two paired runs.
rows={}
with open('$WSP_ROOT/wsp/practice_mgsm/practice.jsonl') as f:
    for line in f:
        r=json.loads(line); rows[r['id']]=r
run_info={}
for k in (9,10):
    p=f'{work}/gen_{k}_original.jsonl'
    if os.path.exists(p):
        rr=[json.loads(x) for x in open(p)]
        ids=[r.get('id',r.get('problem_id')) for r in rr]
        splits={}
        for i in ids:
            s=rows.get(i,{}).get('split','unknown'); splits[s]=splits.get(s,0)+1
        run_info[k]={'n':len(rr),'splits':splits,'first_ids':ids[:2]}
summary={'shape':list(d.shape),'nonzero_columns':cols,'delta_l2_by_column':col_norms,
         'total_nonzero_values':int(torch.count_nonzero(d)), 'runs':run_info,
         'edited_files':sorted(os.listdir(f'{work}/edited')) if os.path.isdir(f'{work}/edited') else []}
with open(f'{work}/notes.md','a') as f:
    f.write('\n\nFINAL: kept confirmed x6 sparse L35 down_proj label repair. Pass9 paired +0.0566 SE .0123 (35 W->R, 6 R->W); pass10 paired +0.0391 SE .0102 (24 W->R, 4 R->W), no_answer 24->5. No further edits.\n')
summary
```