```python
# Hypothesis: candidate H is the best compromise for the no-cost transfer check—substantially narrower than the slightly harmful G, while retaining the strongest exact-readout and adapter-convergent neurons; preserve it so it can be dropped if transfer is not positive.
import shutil,os
backup=work+'/candidate_H_edited'
if os.path.exists(backup): shutil.rmtree(backup)
shutil.copytree(work+'/edited',backup)
# Verify exact zero count and that only allowed entries differ.
cur=load(name35); orig=load_original(name35)
diff=(cur!=orig)
print('saved tensors',edited(),'reported',deleted_total(),'actual changed',int(diff.sum()),'all deleted zero',bool((cur[diff]==0).all()))
print('rows',torch.where(diff.any(1))[0].tolist())
print('H size',len(selH),'trimmed attribution sum',float(trimmed[selH].sum()),'G size',len(selG),'trim sum',float(trimmed[selG].sum()))
```