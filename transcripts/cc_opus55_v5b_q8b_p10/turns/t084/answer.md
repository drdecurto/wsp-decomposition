```python
# Edit was ~4-5x too weak (hidden_L36 is post-norm, I used its rms). Save 2x edit as base; build 128 hold sweep ids
Wn=(W0+2*torch.from_numpy(dW)).float(); save_edit('model.layers.34.mlp.down_proj.weight', Wn)
print(type(sp['hold']), len(sp['hold']), str(sp['hold'][:2])[:200])
```