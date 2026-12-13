```python
# Revert to E3 (P3 component unsupported by evidence: schema errors not reduced, boundary dropped); save final edit and notes
save_edit('model.layers.35.mlp.down_proj.weight', torch.load('best_1/L35_down_E3.pt'))
d=load('model.layers.35.mlp.down_proj.weight')-W0
print(edited(), 'rank', torch.linalg.matrix_rank(d).item(), 'rel', float(d.norm()/W0.norm()))
open('notes.md','a').write("- Pass10 both hold512b E4: 13.1->14.1 (+1.0+-1.1), schema 18, boundary 16.7->8.3. P3 component not supported -> reverted to E3 (final).\n")
```