```python
# The strong edit does not replicate: quantify the confirmation transitions and restore the conservative rank-1 candidate whose dense held-out likelihood improved.
import json,numpy as np,torch,os
O=[json.loads(x) for x in open('gen_9_original.jsonl')]
E=[json.loads(x) for x in open('gen_9_edited.jsonl')]
print('confirmation transitions')
for a,b in zip(O,E):
 if a['correct']!=b['correct']:
  print('GAIN' if b['correct'] else 'LOSS',a['family'],a['language'],a['view'],a['failure'],'->',b['failure'])
# Restore alpha 1 candidate: all 128 disjoint TF items improved in gold-token log probability and no generation regression was observed at alpha<=2.
for n in list(edited()): drop_edit(n)
d=torch.load('candidate_l39_rank1_base.pt',weights_only=False)
for n,x in d.items(): save_edit(n,load_original(n)+x)
with open('notes.md','a') as f:
 f.write('\n## Forward 9 independent confirmation\nCandidate1 effective alpha4 on 256 unseen confirmation prompts: original 31/256, edited 28/256; 7 wrong->right,10 right->wrong, paired diff -1.17pp +/-1.61pp. Strong edit does not generalize: wrong_schema 61 and English 0/24. Do not keep alpha4.\n')
 f.write('\n## Final conservative fallback\nRestored candidate1 alpha1 (L39 up/down/o rank1). Dense teacher forcing on 128 confirmation items: original -3.282969, edited -3.242566 mean logprob, +0.039806 mean paired per-token logprob; every one of 128 sequences improved. Generation at alpha .5,1,2 on tune128: 14,15,14 correct vs original 14-15, no meaningful harm. Use last pass to compare candidate3 conservative alpha1 vs this on all 256 confirmation prompts if possible.\n')
print('restored',edited())
```