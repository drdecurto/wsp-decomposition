```python
# Transfer check negative (-1.4+-2.2; boundary 37->10%, wrong_schema 0->48): drop the edit and submit the original weights
drop_edit('model.layers.35.mlp.down_proj.weight')
open('notes.md','a').write("- Transfer check E3: 40.8->39.5 (-1.4+-2.2), boundary 37->10%, wrong_schema 0->48. DROPPED; submitting original (empty edit).\n")
print(edited())
```