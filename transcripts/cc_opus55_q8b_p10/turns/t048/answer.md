```python
# Save E1 at strength 4 (best in sweep, 0 r->w) and prep TF on edited for plain texts to measure how much of the hint state propagates
Wo=load_original('model.layers.16.mlp.down_proj.weight')
E1=E.clone(); torch.save(E1,f'{W}/E1_delta.pt')
save_edit('model.layers.16.mlp.down_proj.weight',Wo+4*E1)
json.dump(tex[:N],open(f'{W}/plain_texts.json','w'))
print(edited())
```