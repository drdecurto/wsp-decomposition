In-sample, target 15 nats fixes 118 of 148 unit decisions and breaks 1 negative. I'll save it as EDIT#4: the current down_proj[35] plus this rank-1 term, after backing up EDIT#3.

```python
# Build EDIT#4 = EDIT#3 + rank-1 unit-suppression term on down_proj[35] (target 15 nats); back up EDIT#3 first
import shutil, os
if not os.path.exists(f'{W}/best_3_bak'): shutil.copytree(f'{W}/edited', f'{W}/best_3_bak')
beta=15/per_unit
name='model.layers.35.mlp.down_proj.weight'
cur=load(name).double(); orig=load_original(name).double()
dW=-beta*torch.outer(vn, torch.tensor(k))
new=cur+dW
save_edit(name,new.float())
torch.save({'vn':vn,'k':torch.tensor(k),'beta':beta},f'{W}/units_fix.pt')
print('rel dW',float(dW.norm()/orig.norm()),'rel total down35',float((new-orig).norm()/orig.norm()), edited())
os.makedirs(f'{W}/best_4',exist_ok=True); shutil.rmtree(f'{W}/best_4'); shutil.copytree(f'{W}/edited',f'{W}/best_4')
open(f'{W}/notes.md','a').write(f"\n- PASS9 TF raw texts: unit state in mlp_act35 at number end separable (group-CV AUC 0.995). EDIT#4 = EDIT#3 + rank-1 on down_proj35: dW=-beta*vn k^T, k=centered balanced-LR key (median pos proj=1, neg median 0.09), vn=g*(mean U[units]-mean U[quote tokens]) normalized, 15 nats @rms20; in-sample 118/148 unit decisions flipped, 1 neg broken. rel dW {float(dW.norm()/orig.norm()):.4f}. saved best_4 (EDIT#3 in best_3_bak). PASS10 plan: both on confirm_ids (direct compare to pass7 EDIT#3).\n")
```