```python
# Save rank-2 L34 edit, drop ineffective L19 edit; record notes
drop_edit('model.layers.19.mlp.down_proj.weight')
Wn=(W0+torch.from_numpy(dW)).float(); save_edit('model.layers.34.mlp.down_proj.weight', Wn)
np.save('editA_dW_L34.npy', dW.astype(np.float32))
print(edited())
sp=json.load(open('split.json')); print(type(sp), list(sp.keys()) if isinstance(sp,dict) else len(sp))
with open('notes.md','a') as f: f.write("""
- Pass7 sweep of steer19 (L19 const-key v20): no effect (11.7 vs 10.9, 1 w->r). Dropped.
- Pass8 TF (fwd_8): last-pos acts at key-choice positions A(after status: orig 'answer' 158/160, margin answer-facts med 23), B, X1, X2(after expl+facts: 'answer'), N3, N5(after status+facts: ex 101/answer 59).
- Edit 3 (current): rank-2 on L34 down_proj. Keys = dual ridge on L34 mlp_act (A / N5 vs other key positions + 6428 bg tokens from fwd_4), lam 1e-2*meantr, posw 20; held-out groups: A 0.99, others <=0.15; bg non-A max 0.68 (prompt tok). Values: vA=35 logits facts-over-answer, vN=12 logits ex-over-answer (gN*(Wu diff)). Saved editA_dW_L34.npy.
""")
```