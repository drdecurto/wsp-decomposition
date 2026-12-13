```python
# Hypothesis: beta=1 too weak (gap ' null' vs ' "?"' ~15); use larger beta and multi-competitor direction while checking selector background leakage before generation.
import json, numpy as np, torch, os
work='$WSP_ROOT/wsp/runs/ocqwen38max_q8b_p10/work'
name='model.layers.35.mlp.down_proj.weight'

lm=load('lm_head.weight').float().numpy()
norm_w=load('model.norm.weight').float().numpy()
v=np.load(f'{work}/v_qpos_L35.npy')

# multi-competitor direction: target 845 ' null' vs [82729 ' "?"', 330 ' "', 937 ' ?', 30 '?']
target=845
comps=[82729,330,937,30]
dirs=[]
norms=[]
for c in comps:
    d=norm_w*(lm[target]-lm[c])
    norms.append(np.linalg.norm(d))
    dirs.append(d/np.linalg.norm(d))
print('direction norms per comp', norms)
u=np.mean(dirs,0); u/=np.linalg.norm(u)
# linear gain vs each comp: dot(u, norm_w*(lm[target]-lm[c])) = approx norm* cos
gains=[]
for c in comps:
    d=norm_w*(lm[target]-lm[c])
    gains.append(float(np.dot(u,d)))
print('gain per beta vs comps', gains)

# selector leakage on background activations from previous A_bg? It had 960 rows not necessarily same contexts, but check.
A_bg=np.load(f'{work}/A_bg.npy')
sb=A_bg@v
print('bg selector score mean %.2f p90 %.2f p99 %.2f max %.2f' % (sb.mean(), np.percentile(sb,90), np.percentile(sb,99), sb.max()))

# fwd_7 neg scores
meta=json.load(open(f'{work}/fwd_7/meta.json'))
nt=np.array(meta['n_tokens'])
A=np.load(f'{work}/fwd_7/mlp_act_L35.npy')
topk_ids=np.load(f'{work}/fwd_7/topk_ids.npy')
qpos=set([(0,235),(1,216),(3,215),(6,197)])
neg_scores=[]
for i in range(8):
    for t in range(nt[i]):
        if (i,t) not in qpos:
            neg_scores.append(float(A[i,t]@v))
neg_scores=np.array(neg_scores)
print('fwd7 neg score p90 %.2f p99 %.2f max %.2f' % (np.percentile(neg_scores,90), np.percentile(neg_scores,99), neg_scores.max()))

beta=3.5  # gives ~13-16 logit at q positions, likely enough
delta=torch.tensor(beta*np.outer(u, v), dtype=torch.float32)
W_orig=load_original(name)
W_new=W_orig+delta
save_edit(name,W_new)
print('saved beta', beta, 'delta norm', float(delta.norm()))
os.makedirs(f'{work}/edit_v2b', exist_ok=True)
torch.save(W_new, f'{work}/edit_v2b/{name.replace("/","_")}.pt')
json.dump({'beta':beta,'target':845,'comps':comps,'selector':'qpos_top20_norm'}, open(f'{work}/edit_v2b/meta.json','w'), indent=1)
```