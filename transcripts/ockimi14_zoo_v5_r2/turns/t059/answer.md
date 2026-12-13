```python
# Finalize the conservative causal edit: the shared rank-1 L39 output circuit at unit strength, supported by paired held-out teacher forcing; keep all stronger variants rejected.
import torch, json, os, shutil
for n in list(edited()):
    drop_edit(n)
d = torch.load('candidate_l39_rank1_base.pt', weights_only=False)
report = {}
for n, x in d.items():
    save_edit(n, load_original(n) + x)
    # The stored factors are explicitly outer products, hence exact rank 1.
    report[n] = {
        'rank': 1,
        'delta_frobenius': float(x.norm()),
        'original_frobenius': float(load_original(n).norm()),
        'relative_frobenius': float(x.norm() / load_original(n).norm())
    }
os.makedirs('final_candidate_rank1_a1', exist_ok=True)
torch.save(d, 'final_candidate_rank1_a1/deltas.pt')
json.dump(report, open('final_edit_report.json','w'), indent=2)
with open('notes.md','a') as f:
    f.write('\n## Forward 10 and final choice\nCandidate3 full equal-recipe L39 MLP alpha1 on 256 confirmation prompts: exactly 31/256 original and edited, 0 wrong->right and 0 right->wrong (0.00pp +/-0.00pp); one cutoff removed but wrong_answer -2 and wrong_facts +3. No evidence of generation gain.\n')
    f.write('\nSubmitted conservative candidate1 alpha1 instead: 3 exact rank-1 tensors, L39 up/down/o. It has the only direct dense held-out evidence of improvement: +0.039806 mean token logprob over 128 disjoint confirmation items, with all 128 sequences improved; strong alpha4 was rejected after paired confirmation -1.17pp +/-1.61pp. Stronger edits repaired rational answers/status but induced answer-field schema omissions. Unit strength is intended to retain the beneficial direction without that regime.\n')
print(json.dumps(report, indent=2))
print('current edited tensors:', edited())
```