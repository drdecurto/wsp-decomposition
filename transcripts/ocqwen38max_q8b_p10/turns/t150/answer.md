```python
# Hypothesis: fix selector dimension bug (A is 3-D) and rebuild v3 edit with strict q-position selector.
import json, numpy as np, torch, os
work='$WSP_ROOT/wsp/runs/ocqwen38max_q8b_p10/work'
meta=json.load(open(f'{work}/fwd_7/meta.json'))
nt=np.array(meta['n_tokens'])
A=np.load(f'{work}/fwd_7/mlp_act_L35.npy')
D=A.shape[2]
print('D', D)
qpos=[(0,235),(1,216),(3,215),(6,197)]
rows_pos=np.array([A[i,t] for i,t in qpos])
neg_idx=[]
for i in range(8):
    for t in range(nt[i]):
        if (i,t) not in set(qpos):
            neg_idx.append((i,t))
rows_neg=np.array([A[i,t] for i,t in neg_idx])

pos_min=rows_pos.min(0)
neg_p99=np.percentile(rows_neg,99,axis=0)
score=pos_min-neg_p99
cand=np.argsort(score)[::-1][:200]
selected=[]
for j in cand:
    if pos_min[j]>1.0 and neg_p99[j]<2.0:
        selected.append(int(j))
    if len(selected)>=50: break
if len(selected)<10:
    for j in cand:
        if int(j) not in selected and pos_min[j]>0.5 and neg_p99[j]<4.0:
            selected.append(int(j))
        if len(selected)>=50: break
print('selected', len(selected), selected[:20])

v=np.zeros(D, dtype=np.float32)
for j in selected:
    v[j]=max(float(pos_min[j]),0.1)
sp=rows_pos@v; sn=rows_neg@v
print('before norm pos mean %.2f neg p99 %.2f max %.2f'%(sp.mean(), np.percentile(sn,99), sn.max()))
v=v/sp.mean()
sp=rows_pos@v; sn=rows_neg@v
print('after norm pos mean %.2f neg p99 %.2f max %.2f'%(sp.mean(), np.percentile(sn,99), sn.max()))
np.save(f'{work}/v_qpos_strict_L35.npy', v)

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
json.dump({'beta':beta,'selected':selected,'comps':comps}, open(f'{work}/edit_v3/meta.json','w'), indent=1)

items=json.load(open(f'{work}/tf6_items.json'))[:8]
json.dump(items, open(f'{work}/tf7_items.json','w'))
print('tf7 items', len(items))
```