```python
# Hypothesis: the three-seed mean LoRA delta is rank <=48, so its exact leading SVD component can be recovered from a small QR/SVD without forming a full SVD.
name='model.layers.22.mlp.gate_proj.weight'
print(name, load_original(name).shape, load_original(name).dtype)
for ad in ['v2_mined','v2_mined_s1','v2_mined_s2']:
    B,A,scale=adapter_factors(ad,name)
    print(ad, type(B), B.shape, A.shape, B.dtype, A.dtype, scale, float(B.abs().max()), float(A.abs().max()))
d=adapter_delta('v2_mined',name)
print('delta',d.shape,d.dtype,float(d.norm()), 'orig norm',float(load_original(name).norm()))
```