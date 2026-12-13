```python
# Restore A+B: drop L25 edit and re-save the best_2 tensors; verify equality
from safetensors.torch import load_file
drop_edit('model.layers.25.mlp.down_proj.weight')
for f in os.listdir('best_2'):
    d_=load_file('best_2/'+f); (k,v),=d_.items(); save_edit(k, v.float())
ok=all(torch.equal(load(k), load_file('best_2/'+k+'.safetensors')[k].float()) for k in [f[:-12] for f in os.listdir('best_2')])
open('notes.md','a').write("\n## pass9: A+B+C on tc512 = 0.744 vs A+B 0.748 (fmt fails 5->2 but more wrong answers). C DROPPED; reverted to A+B (best_2) = FINAL.\n")
print(edited(), ok)
```