```python
# Hypothesis: edit_v3 measured harmful on held-out (-0.39pp, 0 W->R, 2 R->W); drop it and submit original weights as best evidence-based state.
import os, shutil, json
work='$WSP_ROOT/wsp/runs/ocqwen38max_q8b_p10/work'
name='model.layers.35.mlp.down_proj.weight'
# keep a copy of v3 for record
if not os.path.isdir(os.path.join(work,'rejected_v3')):
    shutil.copytree(os.path.join(work,'edited'), os.path.join(work,'rejected_v3'))
drop_edit(name)
print('edited tensors now:', edited())

# update notes with final conclusion
notes = open(os.path.join(work,'notes.md')).read()
notes += """

## Forward pass 9 (both, holdout 510) testing edit_v3
original acc 0.1392, edited acc 0.1353. Paired difference -0.0039 (SE 0.0028), wrong->right 0, right->wrong 2.
By view: boundary dropped 0.157 -> 0.137, other views unchanged. wrong_facts 70->73, wrong_status 48->49.
Conclusion: edit_v3 (beta 5 null-push through 15 L35 MLP neurons) is harmful; it specifically degraded boundary view. Dropped.

## Final decision
No edit retained. Diagnosis identified two repairable mechanisms (boundary null facts, fraction answer format),
but causal tests of down_proj edits (v1/v2/v2b/v3) showed no measurable gain and v3 showed a reproducible harm on
held-out group_ids. Submitting original weights rather than a harmful edit.
"""
open(os.path.join(work,'notes.md'),'w').write(notes)
print('notes updated')
```