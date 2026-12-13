```python
# Hypothesis: using only the six high-leverage 22/23 MLP tensors preserves the gain and removes late-layer JSON corruption; construct a 2x candidate from the same four v2 recipes.
recipes=['v2_mined','v2_random','v2_translated','v2_no_counterfactual']
cur=edited()
# Recover the exact candidate-A delta before scaling.
deltaA={n:load(n)-load_original(n) for n in cur}
for n in cur: drop_edit(n)
keep=[n for n in cur if '.layers.22.' in n or '.layers.23.' in n]
for n in keep:
    save_edit(n,load_original(n)+2.0*deltaA[n])
print('saved',edited())
for n in keep:
    w=load_original(n); de=load(n)-w
    print(n,tuple(w.shape),'deltaF',float(de.norm()),'relF',float(de.norm()/w.norm()),'rmsrel',float(de.square().mean().sqrt()/w.square().mean().sqrt()))
# preserve exact 8-tensor unscaled candidate A and current 6-tensor candidate on disk
import shutil
shutil.copytree(W+'/edited',W+'/candidateB_6x2',dirs_exist_ok=True)
print('candidate dir files',os.listdir(W+'/edited')[:10])
```