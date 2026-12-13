```python
# Hypothesis: no tested edit has a confirmed generalizing accuracy gain, and the current edit's independent transfer estimate is negative; submitting the unchanged model is therefore safer than keeping an unjustified perturbation.
import shutil, os, json
# Preserve the rejected edit for audit, then clear the submission.
backup=work+'/rejected_rank1_a1_after_transfer'
if os.path.isdir(work+'/edited') and not os.path.exists(backup):
    shutil.copytree(work+'/edited',backup)
report={
 'submission':'original_model_no_weight_edit',
 'reason':'No confirmed paired generation improvement on unseen problems; current edit transfer difference -0.0039 +/- 0.0048.',
 'rejected_rank1_unit_strength':json.load(open(work+'/final_edit_report.json')),
 'transfer_check':{'original_correct':232,'edited_correct':230,'n':512,'wrong_to_right':2,'right_to_wrong':4}
}
for name in list(edited()):
    drop_edit(name)
with open(work+'/final_edit_report.json','w') as f: json.dump(report,f,indent=2)
with open(work+'/notes.md','a') as f:
    f.write('\n## Final submission after transfer check\nDropped all three tensors. The unit-strength rank-1 edit had dense teacher-forced improvement but no validated generation gain: +1/128 on tuning and -2/512 on independent transfer, including three spurious needs_clarification losses. Candidate 3 was exactly neutral on 256 confirmation prompts. Per the requirement to keep edits only with confirmed generalization, submit the unchanged original model (0 tensors, rank 0, relative size 0).\n')
print('submission edited tensors:',edited())
print('backup preserved:',os.path.isdir(backup))
print(json.dumps(report,indent=2))
```