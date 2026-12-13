```python
# Scale for a rank-1 edit on L30 down_proj column 10611 (direct-path estimate)
print('rms M',rms[mM].mean(), 'P',rms[mP].mean())
Wd30=load_original('model.layers.30.mlp.down_proj.weight')
col=Wd30[:,10611]; print('col norm',col.norm().item(), 'col·dvec',(col@dvec).item(), 'dvec norm', dvec.norm().item())
# direct contribution of this neuron at M: act*col·dvec/rms
print('direct contrib M', (47*(col@dvec)/rms[mM].mean()).item())
```