```python
# DLA of the P1-selective L35 neurons: does their down_proj column write 'answer' vs 'facts' at the key-open slot?
Wd=load_original('model.layers.35.mlp.down_proj.weight'); WU=load_original('lm_head.weight'); g=load_original('model.norm.weight')
ids={w:tok.encode(w,add_special_tokens=False).ids for w in ['facts','answer','var','ex','status']}
print(ids)
tid={k:v[0] for k,v in ids.items()}
rms=float(np.sqrt((H35[T=='P1']**2).mean(1)).mean())
def dla(col): 
    s=(WU[[tid['facts'],tid['answer'],tid['var'],tid['ex']]]*g)@col/rms; return [round(float(x),2) for x in s]
for j in [10549,9055,9564,5806,8818,11232]:
    c=Wd[:,j]; print(j,'facts,answer,var,ex per unit:',dla(c),' x muP1',round(float(mu['P1'][j]),2))
```