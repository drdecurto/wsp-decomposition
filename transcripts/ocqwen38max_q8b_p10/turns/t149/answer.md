```python
# Hypothesis: v3 with stricter q-position selector (low negative p99 neurons) and beta=5 will make ' null' top at missing-fact positions while reducing collateral; then verify via TF.
import json, numpy as np, torch, os
work='$WSP_ROOT/wsp/runs/ocqwen38max_q8b_p10/work'
meta=json.load(open(f'{work}/fwd_7/meta.json'))
nt=np.array(meta['n_tokens'])
A=np.load(f'{work}/fwd_7/mlp_act_L35.npy')
topk_ids=np.load(f'{work}/fwd_7/topk_ids.npy')
qpos=[(0,235),(1,216),(3,215),(6,197)]
rows_pos=np.array([A[i,t] for i,t in qpos])
neg_idx=[]
for i in range(8):
    for t in range(nt[i]):
        if (i,t) not in set(qpos):
            neg_idx.append((i,t))
rows_neg=np.array([A[i,t] for i,t in neg_idx])
print('pos', rows_pos.shape, 'neg', rows_neg.shape)

# choose neurons: pos min > threshold, neg p99 low
pos_min=rows_pos.min(0)
neg_p99=np.percentile(rows_neg,99,axis=0)
neg_p90=np.percentile(rows_neg,90,axis=0)
score = pos_min - neg_p99
cand=np.argsort(score)[::-1][:100]
print('j pos_min neg_p99 score')
selected=[]
for j in cand:
    if pos_min[j] > 1.0 and neg_p99[j] < 2.0:
        selected.append(int(j))
        if len(selected) <= 30:
            print(int(j), '%.2f %.2f %.2f'%(pos_min[j], neg_p99[j], score[j]))
    if len(selected) >= 50:
        break
print('selected', len(selected))
if len(selected) < 5:
    # relax
    selected=[]
    for j in cand:
        if pos_min[j] > 0.5 and neg_p99[j] < 5.0:
            selected.append(int(j))
        if len(selected) >= 50: break
    print('relaxed selected', len(selected))

# Build v: weights = pos_min for selected, normalize score pos mean 1
v=np.zeros(A.shape[1], dtype=np.float32)
for j in selected:
    v[j]=pos_min[j]
sp=rows_pos@v; sn=rows_neg@v
print('before norm pos mean %.2f neg p99 %.2f max %.2f'%(sp.mean(), np.percentile(sn,99), sn.max()))
v=v/sp.mean()
sp=rows_pos@v; sn=rows_neg@v
print('after norm pos mean %.2f neg p99 %.2f max %.2f'%(sp.mean(), np.percentile(sn,99), sn.max()))
np.save(f'{work}/v_qpos_strict_L35.npy', v)

# direction average vs comps
lm=load('lm_head.weight').float().numpy()
norm_w=load('model.norm.weight').float().numpy()
target=845; comps=[82729,330,937,30]
dirs=[]
for c in comps:
    d=norm_w*(lm[target]-lm[c]); dirs.append(d/np.linalg.norm(d))
u=np.mean(dirs,0); u/=np.linalg.norm(u)
gains=[float(np.dot(u, norm_w*(lm[target]-lm[c]))) for c in comps]
print('gains per beta', gains)

beta=5.0
name='model.layers.35.mlp.down_proj.weight'
W_orig=load_original(name)
delta=torch.tensor(beta*np.outer(u,v), dtype=torch.float32)
W_new=W_orig+delta
save_edit(name, W_new)
print('saved v3 beta', beta, 'delta norm', float(delta.norm()))
os.makedirs(f'{work}/edit_v3', exist_ok=True)
torch.save(W_new, f'{work}/edit_v3/{name.replace("/","_")}.pt')
json.dump({'beta':beta,'selector':'strict qpos','comps':comps}, open(f'{work}/edit_v3/meta.json','w'), indent=1)

# prepare tf7 items: same 8 boundary items to verify edited topk at q positions
items=[]
with open(f'{work}/tf6_items.json') as f:
    tf6=json.load(f)
for it in tf6[:8]:
    items.append(it)
json.dump(items, open(f'{work}/tf7_items.json','w'))
print('tf7 items', len(items))
```