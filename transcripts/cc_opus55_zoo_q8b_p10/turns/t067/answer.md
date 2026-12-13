```python
# Replace EDIT2 (no gain: sweep pass5 s1 21.1% vs orig 21.9%, s3/s4 break JSON) with EDIT3 = rank-1 L35 down_proj key-value edit at first-key slot
assert torch.allclose(Wd0, load_original('model.layers.35.mlp.down_proj.weight'))
for n in edited(): drop_edit(n)
save_edit('model.layers.35.mlp.down_proj.weight', Wd0+dW)
torch.save({'v':v_,'k':k_},'edit3_vk.pt')
print(edited(), float(dW.norm()/Wd0.norm()))
with open('notes.md','a') as f: f.write("""
- PASS5 sweep EDIT2 on sweep1 ids: orig 21.9, s1 21.1, s2 21.1, s3 12.5, s4 10.2 (schema/json breaks). EDIT2 useless -> dropped.
- PASS6 teacher-forced 16 gold items (fwd_6), hidden L34/35, mlp_act L30-35 per token.
- EDIT3: rank-1 dW on L35 down_proj (v k^T), k = ridge direction in L35 mlp_act selective for first-key slot (proj -22 at slot vs |<=2.3| elsewhere), v sized so logit gap ex-status moves ~+45 at slot (status -20.4, ex +24.6). rel Frobenius 0.065. saved edit3_vk.pt. Goal: model writes "explanation" first (gen_2 showed explanation-first 37.5% vs 10.6%).
""")
```