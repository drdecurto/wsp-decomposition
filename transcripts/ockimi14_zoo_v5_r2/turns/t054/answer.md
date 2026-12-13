```python
# Choose between the two strongest tuning candidates on disjoint confirmation groups: restore candidate 1 at its best effective strength alpha=4.
import torch,json,os
for n in list(edited()): drop_edit(n)
d=torch.load('candidate_l39_rank1_base.pt',weights_only=False)
for n,x in d.items(): save_edit(n,load_original(n)+4*x)
print({n:{'rank':1,'norm':float((4*x).norm()),'relative':float((4*x).norm()/load_original(n).norm())} for n,x in d.items()})
print('confirmation prompts',len(json.load(open('confirm256_ids.json'))))
with open('notes.md','a') as f:
 f.write('\n## Forward 8 candidate4\nSingle v4c seed1 full L39 block rank16. Original 15/128. alpha .5 14; 1 15; 1.5 14; 2 14; 3 19 (12 gains,8 losses; 56 wrong_schema). No elimination of schema degeneration; averaging was not its cause.\n')
 f.write('\n## Current confirmation choice\nRestore candidate1 rank1 L39 up/down/o at effective alpha4 (best tuning score 19/128), evaluate paired against original on 256 confirmation prompts. Alternative candidate3 L39 MLP full mean alpha3 had 18/128 and fewer cutoffs but 43 schema errors.\n')
```