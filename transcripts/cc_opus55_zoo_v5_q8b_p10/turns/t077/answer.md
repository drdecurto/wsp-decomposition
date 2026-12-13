```python
# Set edit to 3x base (between sweep 0.33 and 0.67); build 512 confirmation set: holdout families mean/variance (+ unseen-group train families)
for l in (31,32,33):
    n=f'model.layers.{l}.mlp.down_proj.weight'
    D=torch.from_numpy(np.load(f'editA_delta_L{l}.npy'))
    save_edit(n, load_original(n)+3.0*D)
usedg2=usedg|set(df[df.id.isin(ids)].group_id)
h=df[~df.group_id.isin(usedg2)&~df.id.isin(used)]
hm=h[h.family.isin(['mean','variance'])].groupby('group_id').sample(1,random_state=3)
hm=hm.sample(min(320,len(hm)),random_state=3)
ht=h[~h.family.isin(['mean','variance'])].groupby('group_id').sample(1,random_state=3)
ht=ht.sample(min(512-len(hm),len(ht)),random_state=3)
conf=pd.concat([hm,ht]); print(len(hm),len(ht), conf.family.value_counts().to_dict())
if len(conf)<512:
    extra=h[h.family.isin(['mean','variance'])&~h.id.isin(conf.id)].sample(512-len(conf),random_state=4); conf=pd.concat([conf,extra])
json.dump(conf.id.tolist()[:512],open('conf8_ids.json','w')); print(len(conf), conf.view.value_counts().to_dict())
with open('notes.md','a') as f: f.write("\n- pass7 sweep (128 train-fam, edit A x6 saved): s0.33 +4.7(se3.1), s0.67 +6.3(se2.7), s1 +3.9, s1.5 -2.3. All strengths flip to explanation-first (100%); high strength breaks facts (quoted/'?'). Earlier x1 had no flip because final-norm scale (rms36 >> rms35) underestimated. Now saved = 3x base delta (rel frob ~3.6-4.3%, rank 1 each). base deltas in editA_delta_L*.npy\n")
```