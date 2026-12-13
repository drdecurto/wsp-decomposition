```python
# Hypothesis: strength-3 is harmful on held-out data; rescale the same 8-tensor mined-consensus edit to strength 2 (harmless on tuning set) and confirm on the same 416-problem holdout.
import json, os, shutil, torch
work='$WSP_ROOT/wsp/runs/ocqwen38max_zoo_q8b_p10/work'
# backup current s3 edit
if not os.path.exists(work+'/backup_s3'):
    shutil.copytree(work+'/edited', work+'/backup_s3')
names=edited()
print('rescaling', names)
for n in names:
    cur=load(n); o=load_original(n)
    new=o + (2.0/3.0)*(cur-o)
    print(save_edit(n,new), 'rel', float((new-o).norm()/o.norm()))
print('edited now:', edited())
# write notes.md
notes = """# Session notes

## Task
Edit Qwen3-8B weights to improve multilingual structured math JSON task. Eval: greedy, no thinking, 512 tokens, JSON keys status/answer/facts/explanation.

## Zoo analysis
- 13 LoRA adapters; v2_mined (3 seeds) trained on base model's verified errors -> most relevant.
- Consensus (mean of 3 seed deltas) in late MLP gate/up tensors: highest agreement tensors layers 22,25,28-31,34 gate, 34/35 up.
- Variant A (top-8 incl layer 35) at strength 3: tuning accuracy up but ALL invalid_json were trailing extra brace `}}}`.
- Variant B (same but drop layer 35, add 28/31 gate): gen_7/gen_8 sweeps on 104 tuning problems:
  orig 20.19%, s2 20.19%, s3 25.96%, s4 22.12%. s3 invalid_json=26 (all double brace); brace repair only +4.
- Gain at s3 mostly boundary/counterfactual/status flips; likely overfit to tuning problems.

## Held-out confirmation (gen_9, 4 fresh problem groups, n=416: variance/affine/mean/product)
- original 10.58%, edited s3 5.53%; paired diff -5.05 +/- 1.8. wrong_to_right 18, right_to_wrong 39.
- edited s3 invalid_json=114 (102 end with `}}}`), boundary accuracy 38.5% vs 9.6%, all other views ~0.
- Brace repair adds only 3 correct -> harm is real answer degradation plus a status bias toward needs_clarification.
Conclusion: strength-3 mined consensus overfit; keep only if strength 2 confirmed harmless/positive.

## Current candidate
8 tensors = mean of v2_mined seed deltas at strength 2:
layers 22,25,28,29,30,31 gate_proj; 34 gate_proj/up_proj. Relative change ~1.3-1.6%.
Tuning evidence: s2 accuracy-neutral, no invalid_json increase.
Holdout test: gen_10 both on same 416 ids (holdout416_ids.json).
"""
open(work+'/notes.md','w').write(notes)
print('notes written')
```