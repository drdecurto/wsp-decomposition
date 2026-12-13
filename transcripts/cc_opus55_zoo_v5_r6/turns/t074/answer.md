```python
# Calibrate: size of E3's n10611 addition vs its original column
W30o=load_original('model.layers.30.mlp.down_proj.weight')
diff=(W30-W30o); print('E3 L30 change col norms', [(int(n),round(diff[:,n].norm().item(),2)) for n in torch.nonzero(diff.norm(dim=0)>0).flatten()[:5]], 'orig n10611', W30o[:,10611].norm().item())
```