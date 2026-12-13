```python
# Finish installing the two-rank-1 causal contract edit and record its exact size.
meta7={}
for l,ad,k,mult in [(34,'v2_mined',3,4.0),(35,'v2_mined',7,4.0)]:
    n=f'model.layers.{l}.mlp.down_proj.weight'
    B,A,s=fac(ad,n); d=mult*s*torch.outer(B[:,k],A[k]); o=load_original(n)
    meta7[n]={'rank':1,'adapter':ad,'column':k,'strength':mult,'delta_norm':float(d.norm()),'original_norm':float(o.norm()),'relative_norm':float(d.norm()/o.norm())}
    del B,A,d,o
json.dump(meta7,open(f'{work}/candidate7_meta.json','w'),indent=2)
shutil.copytree(f'{work}/edited',f'{work}/candidate7',dirs_exist_ok=True)
print('edited',edited()); print(json.dumps(meta7,indent=2))
with open(f'{work}/notes.md','a') as f:
    f.write('\nPass 7 amplified shared down28-35 x4/r16: 13/128 vs17, rejected. Logit lens identified layer34 v2_mined down B col3 (slash-over-dot 58.5) and layer35 v2_mined B col7 (null-over-? 106.5). Candidate7 copies just these rank1 components x4.\n')
```