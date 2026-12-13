```python
# Candidate A (blind, from zoo consensus): mean adapter delta x3 on 8 late tensors
def mean_delta(n, adapters=ADAPTERS):
    d=None
    for a in adapters:
        B,A=F[(a,n)]; x=B@A
        d=x if d is None else d+x
    return d/len(adapters)
candA=['model.layers.35.mlp.gate_proj.weight','model.layers.35.mlp.up_proj.weight','model.layers.35.mlp.down_proj.weight','model.layers.35.self_attn.o_proj.weight',
       'model.layers.34.mlp.gate_proj.weight','model.layers.34.mlp.up_proj.weight','model.layers.34.mlp.down_proj.weight','model.layers.30.self_attn.o_proj.weight']
for n in candA:
    save_edit(n, load_original(n)+3*mean_delta(n))
gc.collect(); print(edited())
```