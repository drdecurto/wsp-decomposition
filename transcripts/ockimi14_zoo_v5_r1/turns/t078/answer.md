```python
# Submit A4: the strongest replicated dose on both tuning and transfer; preserve the validated A3 fallback and record final evidence.
from pathlib import Path
import torch, json, shutil, numpy as np
meta=Path('runs/ockimi14_zoo_v5_r1/work')
A_names=[x['name'] for x in json.loads((meta/'candidate_A.json').read_text())['tensors']]
assert set(edited())==set(A_names)
final=[]
for n in A_names:
    W0=load_original(n)
    full=torch.load(meta/'candidate_A_tensors'/(n+'.pt'),map_location='cpu',weights_only=True)
    delta=4.0*(full-W0)
    save_edit(n,W0+delta)
    # LoRA rank 16 per seed; mean of three seeds is at most rank 48 (amplification does not change rank).
    rec={'name':n,'shape':list(W0.shape),'rank_upper_bound':48,'delta_frobenius':float(delta.norm()),'original_frobenius':float(W0.norm()),'relative_delta_frobenius':float(delta.norm()/W0.norm()),'max_abs_delta':float(delta.abs().max())}
    final.append(rec)
    print(rec)
(work/'final_edit_manifest.json').write_text(json.dumps({'edit':'4x mean of three sftv4c LoRA deltas, selected eight tensors','tensors':final},indent=2))
shutil.rmtree(work/'best_final_A4',ignore_errors=True)
shutil.copytree(work/'edited',work/'best_final_A4')
with (work/'notes.md').open('a') as f:
    f.write('\nFINAL A4 saved. 8 tensors, each 4x 3-seed v4c mean LoRA delta, rank<=48. Relative Frobenius: '+str({r['name']:round(r['relative_delta_frobenius'],6) for r in final})+'\nEvidence: A3 valid512 +.05469 SE .0133 (+38/-10). A4 triage128 +.0625 SE .0309 (+12/-4), A3 triage +.04688 SE .0188 (+6/-0). A4 transfer128 +.140625 SE .0380 (+22/-4), accuracy .46875->.609375; A3 only +.02344 SE .0282. A4 improves all transfer families: rectangle +12/48, system +2/40, workrate +4/40; status errors 20->5, wrong answers 42->28, at cost of 9 schema errors. No cut at A4.\n')
print('FINAL SAVED',len(edited()),'tensors')
```