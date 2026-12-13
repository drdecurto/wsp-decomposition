```python
# Hypothesis: adding beta*outer(u, selector) to layer-35 down_proj will boost target tokens with modest collateral; apply first edit and save a copy.
import json, numpy as np, torch, shutil, os

work = '$WSP_ROOT/wsp/runs/ocqwen38max_q8b_p10/work'
name = 'model.layers.35.mlp.down_proj.weight'
W = load(name)
print('orig dtype', W.dtype, W.shape)

v_null = np.load(f'{work}/v_sel_null_L35.npy').astype(np.float32)
v_slash = np.load(f'{work}/v_sel_slash_L35.npy').astype(np.float32)
u_slash = np.load(f'{work}/u_slash_L35.npy').astype(np.float32)
u_null = np.load(f'{work}/u_null_L35.npy').astype(np.float32)
u_null_q = np.load(f'{work}/u_null_q_L35.npy').astype(np.float32)
u_null_avg = (u_null + u_null_q)/2
u_null_avg = u_null_avg / np.linalg.norm(u_null_avg)

beta_null = 3.0
beta_slash = 2.0

delta = beta_slash * np.outer(u_slash, v_slash) + beta_null * np.outer(u_null_avg, v_null)
delta = torch.tensor(delta, dtype=W.dtype)
W_new = W + delta
save_edit(name, W_new)
print('saved edit. delta norm', float(delta.norm()), 'rel to W', float(delta.norm()/W.norm()))

# backup
os.makedirs(f'{work}/edit_v1', exist_ok=True)
torch.save(W_new, f'{work}/edit_v1/{name.replace("/","_")}.pt')
with open(f'{work}/edit_v1/meta.json','w') as f:
    json.dump({'tensors':[name],'beta_null':beta_null,'beta_slash':beta_slash,
               'v_null':'v_sel_null_L35 top30 norm target mean 1',
               'v_slash':'v_sel_slash_L35 top30 norm target mean 1',
               'u_slash':'unit RMS-corrected /-dot dir',
               'u_null':'unit RMS-corrected null-(quote+? avg)'}, f, indent=1)
print('backup done')
```