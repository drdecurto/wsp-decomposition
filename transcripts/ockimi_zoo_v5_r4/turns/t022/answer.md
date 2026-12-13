```python
# Test a compact late-MLP circuit rather than down-only: v4 seed-mean full deltas on layer-35 gate/up/down plus five strongest shared down projections.
# This preserves the trained interaction between SwiGLU gating and readout.
newsel=['model.layers.35.mlp.gate_proj.weight','model.layers.35.mlp.up_proj.weight','model.layers.35.mlp.down_proj.weight',
        'model.layers.24.mlp.down_proj.weight','model.layers.22.mlp.down_proj.weight','model.layers.31.mlp.down_proj.weight',
        'model.layers.23.mlp.down_proj.weight','model.layers.17.mlp.down_proj.weight']
for n in edited(): drop_edit(n)
meta3=[]
for n in newsel:
    avg=sum((s*B@A).float() for B,A,s in [adapter_factors(a,n) for a in ['v4c_8b_s1','v4c_8b_s2','v4c_8b_s3']])/3
    w=load_original(n); save_edit(n,w+avg)
    meta3.append({'name':n,'rank_max':48,'relF':float(avg.norm()/w.norm()),'deltaF':float(avg.norm())})
    print(n,'rel',round(meta3[-1]['relF'],6),'delta',round(meta3[-1]['deltaF'],4))
    del avg,w; gc.collect()
json.dump(meta3,open('candidate3_meta.json','w'),indent=2)
# back up current edits folder and candidate definitions
import shutil, pathlib
if os.path.exists('best_candidates/candidate3'): shutil.rmtree('best_candidates/candidate3')
shutil.copytree('edited','best_candidates/candidate3')
print('edited',edited())
open('notes.md','a').write('\nCandidate3: v4 seed mean full-rank on L35 gate/up/down + down L24,22,31,23,17. Hypothesis SwiGLU circuit needed, not down alone.\n')
```