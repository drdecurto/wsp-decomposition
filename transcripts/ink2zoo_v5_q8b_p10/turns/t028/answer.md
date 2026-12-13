```python
# Try loading a single original tensor alone to see the failure
import gc, torch
t='model.layers.0.mlp.down_proj.weight'
w=load_original(t)
print(w.shape, w.dtype, w.element_size()*w.numel()/1e6, 'MB')
del w; gc.collect(); print('ok')
```