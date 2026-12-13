```python
# Candidate 2: retain the reproducible cross-recipe subspace (rank 4) in the last two attention-output/MLP blocks, rather than over-amplifying one singular mode.
import torch, json, os, time, numpy as np
recipes=[['sft14b_mined','sft14b_mined_s1','sft14b_mined_s2'],
         ['sft14b_random','sft14b_random_s1','sft14b_random_s2'],
         ['sftv3_14b_mined','sftv3_14b_random'],
         ['sftv4c_14b_s1','sftv4c_14b_s2','sftv4c_14b_s3']]
names=[f'model.layers.{l}.{p}.weight' for l in [38,39] for p in ['self_attn.o_proj','mlp.gate_proj','mlp.up_proj','mlp.down_proj']]
for n in list(edited()): drop_edit(n)
stats={}; deltas={}
for n in names:
    t=time.time()
    # Equal weight per training recipe avoids overweighting recipes with more seeds.
    dm=sum(sum(adapter_delta(a,n).float() for a in aa)/len(aa) for aa in recipes)/len(recipes)
    fullnorm=float(dm.norm())
    U,S,V=torch.svd_lowrank(dm,q=8,niter=2)
    d=(U[:,:4]*S[:4])@V[:,:4].T
    save_edit(n,load_original(n)+d)
    deltas[n]=d.cpu()
    stats[n]={'full_norm':fullnorm,'rank4_norm':float(d.norm()),'relative':float(d.norm()/load_original(n).norm()),
              'singular_values':[float(x) for x in S[:8]]}
    print(n.split('weight')[0],stats[n],'secs',round(time.time()-t,1))
torch.save(deltas,'candidate2_l38_l39_recipe_mean_rank4.pt')
json.dump(stats,open('candidate2_stats.json','w'),indent=2)
with open('notes.md','a') as f:
 f.write('\n## Forward 3 dose response\nL39 shared rank1 up/down/o: effective alpha 4/5 gave 19/128 vs original 15/128 (10 wrong->right, 6 right->wrong), alpha 6 17/128, alpha 7 6/128, alpha 8 1/128. Gains chiefly energy exact answers and one infeasible status; harms schema and repetition. TF heldout 128 at alpha1: mean gold-token logprob -3.24257 vs -3.28297 original, +0.03981, all 128 sequences improved.\n')
 f.write('\n## Candidate 2\nEqual-recipe mean deltas (11 adapters, translated excluded), rank-4 truncated SVD, o/gate/up/down at L38 and L39. Testing strengths .5..4 on tune128.\n')
print('saved tensors',len(edited()))
```