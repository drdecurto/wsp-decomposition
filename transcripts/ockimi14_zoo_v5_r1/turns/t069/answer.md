```python
# Restore candidate A from its cached full-weight tensors (the exact edit that showed a positive tune-set dose response).
meta=Path('runs/ockimi14_zoo_v5_r1/work')
cache=meta/'candidate_A_tensors'
A_names=[x['name'] for x in json.loads((meta/'candidate_A.json').read_text())['tensors']]
for n in list(edited()): drop_edit(n)
for n in A_names:
    p=cache/(n+'.pt')
    t=torch.load(p,map_location='cpu',weights_only=True)
    print(n,tuple(t.shape), 'cached delta rel',float((t-load_original(n)).norm()/load_original(n).norm()))
    save_edit(n,t)
print('restored',edited())
print('tune ids same?',json.loads((work/'tune128_ids.json').read_text())[:3])
# Save robust metadata and current best candidate.
import shutil
best=work/'best_A'; shutil.rmtree(best,ignore_errors=True); shutil.copytree(work/'edited',best)
print('best_A copied')
```