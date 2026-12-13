```python
# Final preflight: confirm group-level separation and record the preregistered validation hypothesis before the last generation pass.
import os, json
from pathlib import Path
abswork=Path('$WSP_ROOT/wsp/runs/ockimi_zoo_v5_r7/work')
relwork=Path('runs/ockimi_zoo_v5_r7/work')
print('cwd',os.getcwd(),'abswork',abswork.resolve(),'relwork',relwork.resolve())
split=json.loads((relwork/'group_splits.json').read_text())
tune,hold=set(split['tune']),set(split['hold'])
hold_ids=json.loads((abswork/'final_holdout_ids.json').read_text())
gset={row_by_id[i]['group_id'] for i in hold_ids}
print('holdout groups',sorted(gset),'all designated hold',gset<=hold,'tune overlap',gset&tune)
# Include all prior generation IDs in the leakage check, not just the three ID manifests.
prior=set()
for f in abswork.glob('gen_*.jsonl'):
    for line in open(f):
        try: prior.add(json.loads(line)['id'])
        except Exception: pass
print('overlap with any prior generated ID',len(set(hold_ids)&prior))
notes='''# Notes\n\nOriginal stratified tuning-512 accuracy 0.1406. Dominant failures: wrong_answer 325, wrong_facts 72, wrong_status 29, cut 13, invalid_json 1. Candidate sweeps on a fixed tuning-128 subset: cross-seed averaged late-MLP, single-adapter late-MLP, layer-35 MLP, layer-30 full rank-4, and matched-seed late attention all failed to improve. The shared same-seed v2 late-35 rank-4 MLP+v/o subspace at strength -2 gave 20/128 vs 18/128 original, with 2 wrong->right and 0 right->wrong. Repairs were (1) affine a=0,b!=0: unbounded -> infeasible with facts unchanged, and (2) rate: decimal 894.285... -> exact rational 12520/14 (accepted as 6260/7), consistent with suppressing an overfit late response-selection direction rather than global sharpening. Positive strengths generally hurt. Current edit is exactly that rank-4 five-tensor inverse candidate. Final pass preregistered as paired original/edited generation on 512 unused IDs from 8 designated held-out group_ids; no tuning on these.\n'''
(abswork/'notes.md').write_text(notes)
print('preflight OK; current tensors',len(edited()))
```