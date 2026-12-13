

All helpers verified. Let me persist detailed notes (kernel restarts between jobs), then save `a=1.5` and run the dose pass on fresh A2.

```python
# Write comprehensive notes; then save a=1.5 scaled edit (full tensors) and confirm
import json, os, datetime
from safetensors import safe_open
WORK = "$WSP_ROOT/wsp/runs/q27_zoo_v5/work"

notes = """# NOTES (q27_zoo_v5)
## TASK
Improve Qwen3-8B on multilingual structured math-reasoning (exact-JSON: status/answer/facts/explanation; exact rational strings). Test: 12 instances x 13 langs x 8 views (base, paraphrase, distractor, context_academic, context_business, expansion, boundary, counterfactual). No units. Greedy, no thinking, 512 tok. Only weights. <=8 tensors, no norm/embed/lm_head, no global scale.

## STATE / BUDGET
passes used: 7/10 (pass7 = clean both on 512). Python runs ~74/300.
Edited tensors (CURRENT saved = a=1 mined-MLP): 8 MLP gate/up at L22,23,33,34,35.
WORK/edited/<name>.safetensors hold FULL edited tensors. load_original(name) ok; read edited via safe_open.
Helper scaled_tensors(a): out[name]=(orig + a*(cur-edit - orig)).float() ; verified a=1 reproduces saved exactly (maxdev 0).
mine_seeds = ['v2_mined','v2_mined_s1','v2_mined_s2']; full mined delta per tensor = mean adapter_delta.
Applied edit = ~0.86-0.90 of full mined delta, cos 0.93-0.95 (a=1 ~ 89% of fine-tune change on these tensors).

## BASELINE (original, clean 512, pass7 gen_7_original)
acc 0.162 (SE 0.0163). failures: wrong_answer 324 (wa_value_wrong 312, wa_value_right_fmt 12),
wrong_facts 67, cut 8, wrong_status 28, wrong_schema 2.
=> DOMINANT = truly-wrong math value (61%). Format-only wrong = only 12 (2.3%), NOT a big lever.
wrong_status 28 = boundary/infeasible/unbounded over-predicted as 'solved'.
wrong_facts 67 = model writes '?' string not JSON null; writes expression not value; mis-copied.

## CURRENT EDIT = mined-LoRA direction on top-8-robustness MLP tensors (seed-avg), relL2 ~0.003-0.0045 each.
PASS7 (both, clean 512 A): PAIRED +1.17pp (SE 0.048) => delta/SE=2.4. wrong_to_right=6, right_to_wrong=0.
  acc orig .162 -> edit .174. No new invalid_json/wrong_schema. cut 8->6, facts 67->65.
  by lang: ar .281->.375, es .216->.243, ru .205->.256, (en .108 flat, de .188 flat, it .195 flat).
  by view: base .125->.141, ctx_academic .156->.188. boundary flat .188.
  => real small zero-regression math improvement. NOT format-specific.

## CLEAN SAMPLES (8 views, balanced family x view, no overlap w/ earlier passes)
cleanA_ids.json (512 practice) [pass7]. cleanB_ids.json (512 transfer_check: workrate/rectangle/system).
cleanA2_ids.json (512 practice, seed777). cleanA3_ids.json (512 practice, seed999).
NOTE: ALL 240 group_ids already touched by earlier passes; only row-ids avoided. Edit was derived from ZOO robustness
(rank), not tuned row-wise on these => acceptable as eval, mild overfitting risk.

## DECISION (3 passes left)
pass8: save a=1.5 (≈1.33x fine-tune on these 8 tensors; relL2 ~0.0046-0.0068). BOTH on fresh A2 -> does overshoot help?
pass9: BOTH on cleanB (transfer_check, unseen families) at winning strength -> generalization.
pass10: BOTH at winning strength on fresh A3 -> consistency/robustness.
If a=1.5 >= a=1 and B & A3 both net-positive => keep a=1.5. Else revert to a=1 (re-save).
Backup current a=1 to WORK/best_a1/ before overwriting.
"""
open(WORK+"/notes.md","w").write(notes)
print("notes written, bytes", len(notes))

# backup current a=1
import shutil, os
bk=os.path.join(WORK,"best_a1"); os.makedirs(bk,exist_ok=True)
ed=edited()
for name in ed:
    p=os.path.join(WORK,"edited",name+".safetensors")
    shutil.copy(p, os.path.join(bk,name+".safetensors"))
print("backed up a=1 to best_a1")

# save a=1.5
def scaled_tensors(a):
    out={}
    for name in ed:
        o=load_original(name).float()
        p=os.path.join(WORK,"edited",name+".safetensors")
        with safe_open(p,framework="pt",device="cpu") as sf:
            cur=sf.get_tensor(sf.keys()[0]).float()
        out[name]=(o+a*(cur-o)).float()
    return out
t15=scaled_tensors(1.5)
for name in ed:
    save_edit(name, t15[name].float())
print("saved a=1.5. edited now:", edited())
```