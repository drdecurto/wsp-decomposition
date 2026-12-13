```python
# Inspect adapter tensor naming and a small projection to verify factor orientation before larger variant tests.
print(adapter_tensors('v2_mined')[:14])
for n in ['model.layers.17.self_attn.o_proj.weight','model.layers.25.self_attn.v_proj.weight','model.layers.1.mlp.up_proj.weight']:
    B,A,s=adapter_factors('v2_mined',n)
    print(n,B.shape,A.shape,s, 'Bstd',B.std().item(),'Astd',A.std().item())
```