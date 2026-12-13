```python
# Hypothesis: averaging across decorrelated seeds was destructive; instead test the shared, near-identical same-seed adapter subspace, with full-rank components selected by data ablations.
import shutil, os, itertools, math
# Preserve failed candidate metadata, then clear current edits.
for n in edited(): drop_edit(n)
print('cleared',edited())
# Correct alignment matrix across selected pairs, including same-seed data variants.
allpairs=[('v2_mined','v2_random'),('v2_mined','v2_no_counterfactual'),('v2_mined','v2_translated'),
          ('v2_mined','v3_mined'),('v2_random','v3_random'),('v2_mined_s1','v2_mined_s2'),
          ('v4c_8b_s1','v4c_8b_s2'),('v2_mined','v4c_8b_s1')]
for a,b in allpairs:
    vals=np.array([cossim(a,b,n)[0] for n in sorted(common)])
    print(a,b,'mean',round(vals.mean(),4),'quantiles',np.round(np.quantile(vals,[0,.25,.5,.75,1]),3))
# At layer 30, show delta similarities and relative sizes across projections and data ablations.
for l in [0,5,10,15,20,25,29,30,31,35]:
    vals=[]
    for p in ['mlp.gate_proj','mlp.up_proj','mlp.down_proj','self_attn.q_proj','self_attn.o_proj']:
        n=f'model.layers.{l}.{p}.weight'
        vals.append((p,round(cossim('v2_mined','v2_random',n)[0],2),round(cossim('v2_mined','v2_no_counterfactual',n)[0],2)))
    print(l,vals)
# Inspect full adapter generation-like behavior via teacher forcing is cheaper than guessing from generation.
# Choose 256 held-out rows, gold completions; compare original to single strongest common adapter tensor edit by gold NLL.
# First build single late-layer 30 gate/up/down + layer29 gate/up/down +35 gate/up/down (all full rank16) using one common-seed model.
cand2=[]
for l in [29,30,35]:
    for p in ['mlp.gate_proj','mlp.up_proj','mlp.down_proj']:
        cand2.append((l,p))
# Limit to 8: use gate/up/down at 29,30 and gate/up at35, based on largest norms.
cand2=[(29,'mlp.gate_proj'),(29,'mlp.up_proj'),(29,'mlp.down_proj'),(30,'mlp.gate_proj'),(30,'mlp.up_proj'),(30,'mlp.down_proj'),(35,'mlp.gate_proj'),(35,'mlp.up_proj')]
for l,p in cand2:
    n=f'model.layers.{l}.{p}.weight';d=adapter_delta('v2_mined',n).float();o=load_original(n)
    save_edit(n,o+d)
print('candidate2',[(n,round(float((load(n)-load_original(n)).norm()/load_original(n).norm()),4)) for n in edited()])
# Save candidate1 ability to reconstruct later from function and notes.
with open(WORK+'/notes.md','a') as f:
    f.write('\nCandidate1 mined cross-seed average rank8 sweep at .125/.25/.5/1: acc .1406/.125/.1172/.0781 vs original .1484; no gains. Cross-seed averaging invalid. Replaced with candidate2 single v2_mined full rank16 gate/up/down at layers 29,30 + gate/up 35.\n')
```