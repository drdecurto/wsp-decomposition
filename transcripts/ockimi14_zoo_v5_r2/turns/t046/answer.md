```python
# Inspect adapter algebra directly and compute trustworthy full-delta norms for reproducible recipe means at late layers.
a=ADAPTERS[-1]
n='model.layers.39.mlp.up_proj.weight'
B,A,s=adapter_factors(a,n)
print('factors',B.shape,A.shape,s,B.dtype,A.dtype,'norms',B.norm().item(),A.norm().item())
D=adapter_delta(a,n)
print('delta norm',D.norm().item(),'direct reconstruction error',(D-s*B@A).abs().max().item())
print('original norm',load_original(n).norm().item())
recipes={'v2m':['sft14b_mined','sft14b_mined_s1','sft14b_mined_s2'],
'v2r':['sft14b_random','sft14b_random_s1','sft14b_random_s2'],
'v3':['sftv3_14b_mined','sftv3_14b_random'],
'v4':['sftv4c_14b_s1','sftv4c_14b_s2','sftv4c_14b_s3']}
for n in ['model.layers.39.mlp.gate_proj.weight','model.layers.39.mlp.up_proj.weight','model.layers.39.mlp.down_proj.weight','model.layers.39.self_attn.o_proj.weight']:
 print('\n',n,'orig',load_original(n).norm().item())
 ds={r:sum(adapter_delta(x,n).float() for x in aa)/len(aa) for r,aa in recipes.items()}
 for r,d in ds.items(): print(r,'norm',d.norm().item(),'rel',d.norm().item()/load_original(n).norm().item())
 dall=sum(ds.values())/4
 print('all norm',dall.norm().item())
 # all individual deltas against recipe means
 print('cosines recipe means')
 for r1 in ds:
  print(r1,[round(float(torch.nn.functional.cosine_similarity(ds[r1].flatten(),ds[r2].flatten(),dim=0)),3) for r2 in ds])
```