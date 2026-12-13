```python
# Debug: why dla is zero
print(type(d), d.dtype, np.abs(d).max(), dd.dtype, dd.abs().max())
w=load_original('model.layers.35.mlp.down_proj.weight')[:,7079]; print(w.dtype, w.abs().max(), float(w@dd))
```