```python
# Hypothesis: the dominant singular direction of each cross-seed mined gate update carries the shared repair, while lower-rank seed-specific components drive malformed LaTeX/JSON; an 8-way rank-1 edit should retain gains with fewer side effects.
import shutil, json, torch, os, numpy as np
backup=work+'/best_mined_gate22_29_x4'
if not os.path.exists(backup): shutil.copytree(work+'/edited',backup)
info={}
for l in layers:
    n=f'model.layers.{l}.mlp.gate_proj.weight'
    orig=load_original(n)
    # Recompute the cross-seed mean, then retain only its reproducible dominant direction.
    mean=sum(adapter_delta(a,n).float() for a in ['v2_mined','v2_mined_s1','v2_mined_s2'])/3
    u,s,v=torch.linalg.svd(mean,full_matrices=False)
    d1=(s[0]*torch.outer(u[:,0],v[0]))
    save_edit(n,orig+4*d1)
    info[n]={'strength':4,'rank':1,'relative_frobenius':float(4*d1.norm()/orig.norm()),
             'fraction_of_mean_delta_norm':float(d1.norm()/mean.norm()),
             'top_singular_value':float(s[0]),'second_singular_value':float(s[1]),
             'top_output_neurons':torch.topk(u[:,0].abs(),5).indices.tolist()}
json.dump(info,open(work+'/rank1_edit_info.json','w'),indent=2)
with open(work+'/notes.md','a') as f:
 f.write('\nPass7 hold384 mined mean gates22-29 x4: orig .1354 edited .2214, paired +.0859 SE .0169, 39WR 6RW. Gains broad; invalid JSON 3->29, chiefly unescaped LaTeX and unevaluated arithmetic strings. Mean delta is 68-80% top-singular energy.\nTesting rank1 of cross-seed mean at base x4, to isolate shared mechanism and reduce side effects.\n')
print(json.dumps({k.split('.')[2]:v for k,v in info.items()},indent=2))
```