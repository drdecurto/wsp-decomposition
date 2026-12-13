```python
# Hypothesis: v1 targeted wrong token ('null'), actual target in pretty-printed facts is ' null' (845) vs ' "?"' (82729); build v2 direction and q-position selector, then replace layer-35 edit.
import json, numpy as np, torch, os

work='$WSP_ROOT/wsp/runs/ocqwen38max_q8b_p10/work'
name='model.layers.35.mlp.down_proj.weight'

# direction for ' null' vs ' "?"'
lm=load('lm_head.weight').float().numpy()
norm_w=load('model.norm.weight').float().numpy()
d = norm_w*(lm[845]-lm[82729])
u = d/(np.linalg.norm(d)+1e-12)
print('direction norm', np.linalg.norm(d))

# q-position selector from fwd_7
meta=json.load(open(f'{work}/fwd_7/meta.json'))
nt=np.array(meta['n_tokens'])
A=np.load(f'{work}/fwd_7/mlp_act_L35.npy')
topk_ids=np.load(f'{work}/fwd_7/topk_ids.npy')
qpos=[]
for i in range(8):
    T=nt[i]
    for t in range(T):
        tid=int(topk_ids[i,t,0])
        s=tok.decode([tid])
        if s in [' "?"',' ?','?'] and t>150:
            qpos.append((i,t))
print('qpos', qpos)
rows_pos=np.array([A[i,t] for i,t in qpos])
neg=[]
for i in range(8):
    T=nt[i]
    for t in range(T):
        if (i,t) not in set(qpos):
            neg.append(A[i,t])
rows_neg=np.array(neg)
sd=rows_neg.std(0)+1e-6
z=(rows_pos.mean(0)-rows_neg.mean(0))/sd
K=20
th=np.sort(z)[-K]
v=np.where(z>=th,z,0)
s_pos=rows_pos@v; s_neg=rows_neg@v
v=v/s_pos.mean()
print('selector pos mean after norm', float((rows_pos@v).mean()), 'neg p99', float(np.percentile(rows_neg@v,99)))
np.save(f'{work}/v_qpos_L35.npy', v.astype(np.float32))
np.save(f'{work}/u_null_v2.npy', u.astype(np.float32))

# choose beta: want residual shift beta at qpos; delta logit approx beta*||d||^2? If u unit, residual shift beta*u; delta ~ beta*||d||? Let's compute linear approx delta = beta*dot(u, d) = beta*||d|| since d=||d||*u.
print('linear logit delta per beta', np.linalg.norm(d))
beta=0.3  # ~1.4 logits? wait norm d 4.73 => beta 0.3 => +1.42
# maybe need 5+; use beta 1.0 -> +4.7
beta=1.0

# Replace edit: original + only null v2 (remove previous)
W_orig=load_original(name)
delta=torch.tensor(beta*np.outer(u, v), dtype=W_orig.dtype)
W_new=W_orig+delta
save_edit(name, W_new)
print('delta norm', float(delta.norm()), 'rel', float(delta.norm()/W_orig.norm()))
os.makedirs(f'{work}/edit_v2', exist_ok=True)
torch.save(W_new, f'{work}/edit_v2/{name.replace("/","_")}.pt')
json.dump({'beta':beta,'target':' null 845','comp':' "?" 82729','selector':'qpos_top20_norm'}, open(f'{work}/edit_v2/meta.json','w'), indent=1)
```