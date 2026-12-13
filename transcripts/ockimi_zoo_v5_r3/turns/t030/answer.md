```python
# Candidate 6: denoise across aligned v2 data recipes (not independent seeds) and target the observed rational-format conversion.
for n in edited():drop_edit(n)
# Use the distributed q/k circuit, retaining the only observed rational repair, and strengthen it moderately.
# Compare with v4 status-diverse mixture to avoid overfitting v2 recipe idiosyncrasies.
recipes=['v2_mined','v2_random','v2_no_counterfactual','v2_translated']
chosen=[]
for l in [8,16,24,32]:
    for p in ['q_proj','k_proj']:
        chosen.append(f'model.layers.{l}.self_attn.{p}.weight')
for name in chosen:
    orig=load_original(name).float();delta=sum(adapter_delta(a,name).float() for a in recipes)/len(recipes)
    save_edit(name,orig+2.0*delta)
# Save candidate files for later restoration if needed.
import shutil
if os.path.isdir(work+'/cand6'):shutil.rmtree(work+'/cand6')
shutil.copytree(work+'/edited',work+'/cand6')
with open(work+'/notes.md','a') as f:
    f.write('\nCandidate5 q/k layers8,16,24,32: dev128 strengths1 0 net; strengths2/4 +1 (same affine decimal->rational repair), no regressions. This is the only nonnegative dose-responsive circuit so far.\n')
    f.write('Candidate6: same q/k, v2 four aligned data-recipe average, strength2. Test full512 paired, with held-out half for final assessment.\n')
print('saved candidate6',edited())
```