```python
# Extend the established late-layer dose-response beyond alpha=4 by baking a 4x reference edit, while preserving the original rank-1 candidate.
import shutil, os, torch, json
os.makedirs('best_rank1_a1',exist_ok=True)
for n in edited():
    shutil.copy2(os.path.join('edited',os.path.basename(n)+'.safetensors'), os.path.join('best_rank1_a1',os.path.basename(n)+'.safetensors')) if os.path.exists(os.path.join('edited',os.path.basename(n)+'.safetensors')) else None
# Robustly save each tensor itself, since the harness's filenames are an implementation detail.
torch.save({n:load(n)-load_original(n) for n in edited()},'candidate_l39_rank1_base.pt')
for n in list(edited()):
    o=load_original(n); d=load(n)-o
    save_edit(n,o+4*d)
print({n:float((load(n)-load_original(n)).norm()) for n in edited()})
print('tune ids',len(json.load(open('tune128_ids.json'))))
```