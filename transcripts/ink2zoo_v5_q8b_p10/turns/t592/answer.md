```python
try:
    d = adapter_delta('v2_mined', 'model.layers.0.mlp.down_proj.weight')
    print(type(d), d.shape if hasattr(d,'shape') else None)
except Exception as e:
    print('err', e)
```