```python
# Inspect work folder, current edit, and the prepared pass-8 TF items
print(sorted(os.listdir('.')))
print(edited())
d=load('model.layers.19.mlp.down_proj.weight')-load_original('model.layers.19.mlp.down_proj.weight')
print('dW norm',d.norm().item())
print(type(texts8), len(texts8), type(meta8), str(meta8)[:300] if not isinstance(meta8,list) else (len(meta8), str(meta8[:2])[:300]))
print(open('notes.md').read()[-1500:])
```