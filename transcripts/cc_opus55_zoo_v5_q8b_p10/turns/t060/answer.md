```python
# Rescale edit A by K=10 so the sweep range covers the (unknown) raw final-residual scale; sweep on gen_1 problems (baseline 16%)
K=10.0
for L in Ls:
    nm=f'model.layers.{L}.mlp.down_proj.weight'; W0=load_original(nm); W=load(nm)
    save_edit(nm, W0+K*(W-W0))
print({L: float((load(f'model.layers.{L}.mlp.down_proj.weight')-load_original(f'model.layers.{L}.mlp.down_proj.weight')).norm()/load_original(f'model.layers.{L}.mlp.down_proj.weight').norm()) for L in Ls})
random.seed(3); sw7=random.sample(ids,128); json.dump(sw7,open('sweep7_ids.json','w'))
print(np.mean([x['correct'] for x in o if x['id'] in set(sw7)]), np.mean([x['correct'] for x in g3 if x['id'] in set(sw7)]))
```