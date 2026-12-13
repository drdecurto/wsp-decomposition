```python
# Hypothesis: sparse late modules cannot implement arithmetic; build a single coherent layer-35 block from the seed-stable v4 recipe (q/k/v/o + gate/up/down + L30 o_proj).
# This preserves the trained rank-16 factors rather than diluting them across incompatible recipes.
for n in edited(): drop_edit(n)
cand4=[f'model.layers.35.self_attn.{p}_proj.weight' for p in ['q','k','v','o']]+[f'model.layers.35.mlp.{p}_proj.weight' for p in ['gate','up','down']]+['model.layers.30.self_attn.o_proj.weight']
meta4={}
for n in cand4:
    d=sum(adapter_delta(a,n) for a in recipes['v4'])/3
    w=load_original(n); save_edit(n,w+d)
    meta4[n]={'rank':16,'relative_fro':float(d.norm()/w.norm()),'abs_fro':float(d.norm())}
json.dump(meta4,open(WORK+'/candidate_v4_l35_meta.json','w'),indent=2)
shutil.copytree(WORK+'/edited',WORK+'/candidate_v4_l35',dirs_exist_ok=True)
print('candidate4',edited());print({n:round(v['relative_fro'],5) for n,v in meta4.items()})
with open(WORK+'/notes.md','a') as f:
    f.write('\nCandidate3 attention+MLP consensus sweep128: original14; .5=14, 1=15 (+1/-0),2=14,3=13,4=14. Flat exact accuracy, JSON degrades >=3. Rejected.\n')
    f.write('Candidate4: coherent seed-averaged v4 full L35 block q/k/v/o/gate/up/down plus L30 o_proj, all exact rank16. Rationale preserve recipe-specific GSM8K arithmetic circuit instead of cross-recipe cancellation. Sweep next.\n')
```