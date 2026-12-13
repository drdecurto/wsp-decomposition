```python
# Finalize and verify the selected strength-3 rank-8 consensus edit; preserve a recovery copy and report exact sizes.
import os,json,shutil,torch,pandas as pd,numpy as np
work='$WSP_ROOT/wsp/runs/ockimi31_zoo_r2_q8b_p10/work'
assert set(edited())==set(names8) if 'names8' in globals() else True
rows=[]
for n in edited():
    w=load_original(n); cur=load(n); d=cur-w
    rel=(d.norm()/w.norm()).item()
    rows.append({'tensor':n,'shape':list(w.shape),'rank':8,'delta_fro':d.norm().item(),'relative_fro':rel})
    assert w.shape==cur.shape and 'norm.weight' not in n and 'embed_tokens' not in n and 'lm_head' not in n
json.dump(rows,open(work+'/final_edit_meta.json','w'),indent=2)
if os.path.exists(work+'/best_final'):shutil.rmtree(work+'/best_final')
shutil.copytree(work+'/edited',work+'/best_final')
with open(work+'/notes.md','a') as f:f.write('''\n## Final dose pass10 and selection\nOn 128 additional untouched-group rows enriched to 50% boundary, effective strengths 2,2.5,3,4 gave paired gains +0.78,+14.84,+17.97,+14.06pp. At selected strength3: 26 wrong->right,3 right->wrong, SE3.91pp; nonboundary accuracy tied strength2.5 while boundary was higher. Retain strength3. Final edit is eight rank8 tensors, relative Frobenius sizes in final_edit_meta.json.\n''')
print(pd.DataFrame(rows).to_string(index=False))
print('low-rank parameter footprint',sum(r*(shape[0]+shape[1]) for r,shape in [(8,x['shape']) for x in rows]))
print('saved tensors',len(edited()))
```