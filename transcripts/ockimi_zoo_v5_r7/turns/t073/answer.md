```python
# Revert the unconfirmed candidate: it had zero paired held-out gain and increased truncation/JSON failures, so retaining it is not justified.
import json
from pathlib import Path
work=Path('$WSP_ROOT/wsp/runs/ockimi_zoo_v5_r7/work')
meta=json.loads((work/'final_candidate_meta.json').read_text())
for name in list(edited()):
    drop_edit(name)
notes=(work/'notes.md').read_text()
notes += '''\nFINAL HELD-OUT VALIDATION (pass 10, 512 unused practice IDs from 70 designated held-out groups): original 73/512 = 0.142578; inverse-late35 edit 73/512 = 0.142578. Paired difference 0.0000, SE 0.0039; 2 wrong->right and 2 right->wrong. On the eight actual test views (excluding extra practice-only units view), original 73/456 and edited 72/456, difference -0.00219. Edit increased invalid_json 4->13 and cut-at-limit 12->24; mean tokens 175.0->186.8, despite wrong_status 36->29 and wrong_facts 84->68. It repaired one exact-rational affine case but decimalized two previously correct affine answers. Thus the tuning-only +2/128 did not replicate. Candidate preserved in best_inverse_late35 and final_candidate_meta.json; ALL FIVE EDITS DROPPED. Submission is the unmodified original because no tested targeted edit had positive held-out evidence.\n'''
(work/'notes.md').write_text(notes)
print('remaining edited tensors:',edited())
print('submitted edit size: 0 tensors, 0 rank, 0 relative change')
```