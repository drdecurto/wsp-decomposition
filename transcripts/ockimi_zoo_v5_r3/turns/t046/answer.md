```python
# Hypothesis: candidate6's archived tensors can be restored exactly; its zero paired loss and reduced token truncation make it the best-supported submission.
from safetensors.torch import load_file
for path in glob.glob('cand6/*.safetensors'):
 name=os.path.basename(path)[:-len('.safetensors')]
 t=load_file(path)
 save_edit(name,t)
for n in edited():
 o=load_original(n); d=load(n)-o
 u,s,v=torch.linalg.svd(d,full_matrices=False)
 print(n,'rel',float(d.norm()/o.norm()),'numerical_rank_1e-6',int((s>s[0]*1e-6).sum()),'topfrac',float(s[0]**2/(s*s).sum()))
with open(work+'/notes.md','a') as f:
 f.write('\nFinal decision: restore candidate6 distributed q/k layers8/16/24/32, v2 four-recipe average at strength2. Panel512 exactly 0 net (0 transitions), fewer cuts 12->7 and invalid JSON 4->2; candidate7 negative on confirmation. Automatic transfer check will determine whether to retain candidate6.\n')
print('restored',edited())
```