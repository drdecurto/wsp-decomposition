```python
# Edit B: project L34/228 and L35/3300 columns off the (centered) 'Answer' unembedding direction; they suppress 'Answer' by ~4.5 logits each at final line in all languages, ~inactive mid-reasoning.
uA=(gFt*(WU[16141]-WU.mean(0)))
for L,j in [(34,228),(35,3300)]:
    n=f'model.layers.{L}.mlp.down_proj.weight'; Wd=load(n).clone()
    w=Wd[:,j].clone(); Wd[:,j]=w-(w@uA)/(uA@uA)*uA
    print(L,j,'rel change',round(float((Wd[:,j]-w).norm()/w.norm()),3),'Answer logit eff before/after', round(float((WU[16141]-WU.mean(0))@(gFt*w)),3), round(float((WU[16141]-WU.mean(0))@(gFt*Wd[:,j])),4))
    save_edit(n,Wd)
fmt=g1[g1.failure.isin(['no_answer_line','unparsable_answer'])&(g1.language!='ru')].id.tolist()
fmt+= mg[mg.failure_e.isin(['no_answer_line','unparsable_answer'])].id.tolist()
diag_ids=set(json.load(open('diag_ids.json')))
held=[x['id'] for x in pr if x['id'] not in diag_ids and x['language']!='ru']
fmt=list(dict.fromkeys(fmt)); sw2=fmt+list(rng.choice(held,128-len(fmt),replace=False))
json.dump(sw2,open('sweep2_ids.json','w')); print(len(fmt), len(sw2))
```