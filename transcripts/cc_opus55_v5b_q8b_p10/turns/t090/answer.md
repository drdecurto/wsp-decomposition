```python
# Drop the edit: the transfer-check gain (+1.2 ± 2.3) is within one standard error and the boundary view regresses sharply
drop_edit('model.layers.34.mlp.down_proj.weight'); print(edited())
with open('notes.md','a') as f: f.write("- Transfer check 512: +1.2 se 2.3 (71 w->r, 65 r->w); boundary 37%->10%, wrong_schema 0->48, wrong_facts 55->79, wrong_answer 204->146. Not significant -> DROPPED; submitting original.\n")
```