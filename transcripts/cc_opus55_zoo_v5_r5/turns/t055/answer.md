```python
# Hypothesis: the 'explanation-first' logit signal is written late (L26-32); early increments only suppressed 'status'. Write the full late direction d_32 at L24 via the first-key-gated rank-1 down_proj edit
for l in [18,20,22]: drop_edit(f'model.layers.{l}.mlp.down_proj.weight')
name='model.layers.24.mlp.down_proj.weight'; W0=load_original(name)
dW=torch.tensor(np.outer(dirs[32],keys[24]),dtype=torch.float32); save_edit(name,W0+dW)
print(edited(), (dW.norm()/W0.norm()).item(), np.linalg.norm(dirs[32]))
lmh=load_original('lm_head.weight').double().numpy(); gN=load_original('model.norm.weight').double().numpy()
lens=lmh@(dirs[32]*gN); print([tok.decode([int(t)]) for t in np.argsort(-lens)[:10]], [tok.decode([int(t)]) for t in np.argsort(lens)[:6]])
shutil.copytree('edited','cand_steer2',dirs_exist_ok=True)
open('notes.md','a').write("- pass7 sweep cand_steer1 (L18-24 increments d_{l+2}-d_l, gated keys, rel 2-5%): HARMFUL -3..-12pt, first key becomes answer-key name (wrong_schema), not 'explanation'. Early dirs only suppress status.\n- cand_steer2: L24 down_proj += d_32 (x) k24.\n")
```