```python
# Construct a narrow final-layer explanation-vs-status circuit edit on the one consistently active opening gate neuron 2688.
# Add a multiple of its existing readout and a token-specific explanation direction; do not touch embeddings/lm_head/final norm.
for n in edited(): drop_edit(n)
D=load_original('model.layers.35.mlp.down_proj.weight').clone()
E=load_original('lm_head.weight')
j=2688
v=D[:,j].clone()
# Difference direction, normalized to the existing readout norm; coefficient alpha supplies dose response.
d=(E[35890]-E[2829]).clone(); d=d/d.norm()*v.norm()
# mostly amplify existing circuit, plus token-specific component; rank-one only
D[:,j]=v + 0.6*v + 0.8*d
save_edit('model.layers.35.mlp.down_proj.weight',D)
print('edit delta norm',float((D[:,j]-v).norm()),'orig',float(v.norm()),'edited',edited())
# save backup and notes
import shutil
shutil.copytree('edited','candidate_exp1',dirs_exist_ok=True)
with open('notes.md','a') as f:f.write('\nCandidate exp1: L35 down neuron 2688 (only consistently active opening-gate channel aligned with explanation-status unembedding difference). delta=.6*v+.8*norm(v)*unit(E_explanation-E_status). Hypothesis explanation-first prevents answer commitment before computation.\n')
# 128 stratified probe problems from diagnostic failures and successes, disjoint from future heldout
probe_gen=[]
for fam in sorted(byfam):
 gs=[g for g in gen if rowmap[g['id']]['family']==fam]
 wr=[g for g in gs if not g['correct']][:16]; ok=[g for g in gs if g['correct']][:5]
 probe_gen += [g['id'] for g in wr+ok]
json.dump(probe_gen,open('probe_gen_ids.json','w'))
print('probe n',len(probe_gen),collections.Counter(rowmap[x]['family'] for x in probe_gen))
del D,E
```