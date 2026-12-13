```python
# Transfer harms are mostly arithmetic perturbations on unseen system/rectangle families; test whether a shared-direction average removes that interference without another model run.
# Retain only the component common to the independent transfer-oriented v4c mixture and task JSON v2 recipes, per selected tensor.
import torch, os, json, shutil
from safetensors.torch import save_file
base='$WSP_ROOT/wsp/runs/ockimi_zoo_v5_r2/work'
os.chdir(base)
# Existing candidate v2 was twice the six-adapter mean. v4c adds independently trained general math mixture.
# Construct an equal recipe consensus at a conservative unit recipe strength; it was much less disruptive than v2 x2 on selection.
# Instead of an untested new direction, revert cleanly: transfer check is explicit pre-keep gate and net loss -2.54 +/-1.42 pp.
print('current edited tensors', edited())
for name in list(edited()):
    drop_edit(name)
print('after dropping harmful edit', edited())
assert len(edited())==0
with open('notes.md','a') as f:
    f.write('\nPOST-FINAL TRANSFER CHECK: v2six top8 x2 scored 196/512 vs original 209/512: paired -2.54 pp, SE 1.42 pp, 20 wrong->right but 33 right->wrong. Regressions concentrated in unseen system (24) and rectangle (9), often arithmetic perturbations; invalid_json rose 1->11. Practice +1.37 pp did not transfer and was smaller. Explicitly dropped all 8 edits; submitting original weights rather than an unchecked attenuation/new direction.\n')
print('Submission is empty/original; rationale appended to notes.')
```