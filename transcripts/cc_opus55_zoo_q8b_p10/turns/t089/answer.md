```python
# Set EDIT4 at strength 2 (best sweep acc +3.9pt; decimals 81->69, fractions 7->21) and confirm on 512 disjoint held-out ids
save_edit('model.layers.20.mlp.down_proj.weight', W20+2*dW4)
print(edited(), 'rel', float((2*dW4).norm()/W20.norm()), torch.linalg.matrix_rank(2*dW4).item())
import shutil; shutil.copytree('edited','best_edit4_s2',dirs_exist_ok=True)
with open('notes.md','a') as f: f.write("""
- PASS9 sweep EDIT4 on sweep3_ids: orig 14.1; s1 17.2 (+3.1+-1.5, 4/0), s2 18.0 (+3.9+-2.3, 7/2), s3 16.4, s4 17.2. Mechanism dose-response: decimal answers 81->73->69->55->45, fractions 7->13->21->25->33. Remaining errors = arithmetic.
- CURRENT: EDIT4 at s=2 saved (copy best_edit4_s2). pass10 = both on conf_ids.json (512 B, disjoint).
""")
```