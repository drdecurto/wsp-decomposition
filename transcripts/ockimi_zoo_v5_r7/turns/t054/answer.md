```python
# Candidate 6: matched-seed recipe average on the complete value/output attention pathway of the last two layers.
# v/o agreement across independent recipes is .71-.80 here, much stronger than for MLPs; all four tensors in each layer stay within the 8-tensor cap.
# Full LoRA rank is retained because truncating to rank4 previously introduced accuracy losses at unit dose.
for n in edited(): drop_edit(n)
sel6=[(l,p) for l in [34,35] for p in ['self_attn.q_proj','self_attn.k_proj','self_attn.v_proj','self_attn.o_proj']]
meta6=[]
for l,p in sel6:
    n=f'model.layers.{l}.{p}.weight'; d1=getdelta('v2_mined_s1',l,p); d2=getdelta('v4c_8b_s1',l,p)
    d=(d1+d2)/2; o=load_original(n); save_edit(n,o+d)
    meta6.append({'name':n,'rank':16,'delta_norm':float(d.norm()),'orig_norm':float(o.norm()),'relative':float(d.norm()/o.norm()),'matched_recipe_cosine':cosd(d1,d2)})
print(json.dumps(meta6,indent=2));open('candidate6_meta.json','w').write(json.dumps(meta6,indent=2))
with open('notes.md','a') as f:
 f.write('\nCandidate4 rank4 v4 layer30 all+35o sweep .5/1/2/3/4: .1406/.125/.1328/.1328/.1406 vs .1484; rejected.\n')
 f.write('Candidate5 shared v2 late35 rank4 MLP+v/o: strengths -2/1/2/3/4 = .1562/.1094/.125/.1406/.1172 vs .1406 original; only -2 gives +2, no losses, but tuning noise.\n')
 f.write('Found same-seed cross-recipe cosines .5-.8 (earlier seed42 cross-recipe ~.1): initialization alignment matters. Candidate6 averages matched seed1 v2/v4 on full attention q/k/v/o layers34,35.\n')
```