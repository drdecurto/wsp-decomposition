```python
# Hypothesis: boundary failure persists because we boosted token 'null' (2921), but actual pretty-printed target is ' null' (845) while competitor is ' "?"'; compute correct token direction and a q-position selector from fwd_7.
import json, numpy as np
work='$WSP_ROOT/wsp/runs/ocqwen38max_q8b_p10/work'

# tokenizer ids
def enc(s): return tok.encode(s, add_special_tokens=False).ids
for s in [' null', ' "?"', ' ?', '?', ' null,\n', ' "', '": "', '":"']:
    ids=enc(s)
    decs=[tok.decode([i]) for i in ids]
    print(repr(s), ids, decs)

# known from earlier: ' null' [845], ' ?' [937], '?' [30]
# find id for ' "?"'
qq_ids = enc(' "?"')
print('qq_ids', qq_ids)

lm = load('lm_head.weight').float().numpy()
norm_w = load('model.norm.weight').float().numpy()

t_null_space = 845
# competitor: first id of ' "?"' if single, else maybe use token '?': actually topk shows ' "?'' as one token? Need id.
qq_id = qq_ids[0]
# also competitor '?' 30 and ' ?' 937
for tid in [845, qq_id, 30, 937, 1]:
    print(tid, repr(tok.decode([tid])))

# directions in residual space approximated by norm_w*(row_t - row_c)
def dir_eff(target, comp):
    d = norm_w * (lm[target] - lm[comp])
    return d / (np.linalg.norm(d)+1e-12), np.linalg.norm(norm_w*(lm[target]-lm[comp]))

u_null_v2, norm_v2 = dir_eff(845, qq_id)
print('u_null_v2 norm preunit', norm_v2)
# also average vs several competitors
comps=[qq_id,30,937]
dirs=[]
for c in comps:
    d=norm_w*(lm[845]-lm[c])
    dirs.append(d/np.linalg.norm(d))
u_null_v2_avg=np.mean(dirs,0); u_null_v2_avg/=np.linalg.norm(u_null_v2_avg)
np.save(f'{work}/u_nullspace_v2.npy', u_null_v2.astype(np.float32))
np.save(f'{work}/u_nullspace_v2_avg.npy', u_null_v2_avg.astype(np.float32))

# Build q-position selector from fwd_7
meta=json.load(open(f'{work}/fwd_7/meta.json'))
nt=np.array(meta['n_tokens'])
A=np.load(f'{work}/fwd_7/mlp_act_L35.npy')
topk_ids=np.load(f'{work}/fwd_7/topk_ids.npy')
# collect positions whose top1 token is qquote or space q (but restrict to boundary items first 8)
qpos=[]
for i in range(8):  # boundary items
    T=nt[i]
    for t in range(T):
        tid=int(topk_ids[i,t,0])
        s=tok.decode([tid])
        if s in [' "?"', ' ?', '?'] and t > 150:
            qpos.append((i,t))
print('qpos', len(qpos), qpos[:20])

# positive activations vs all other positions from same texts
rows_pos=np.array([A[i,t] for i,t in qpos])
neg=[]
for i in range(8):
    T=nt[i]
    for t in range(T):
        if (i,t) not in set(qpos):
            neg.append(A[i,t])
rows_neg=np.array(neg)
print('pos', rows_pos.shape, 'neg', rows_neg.shape)
sd=rows_neg.std(0)+1e-6
z=(rows_pos.mean(0)-rows_neg.mean(0))/sd
top=np.argsort(z)[::-1][:200]
# evaluate simple top-k selector
for K in [10,20,50]:
    th=np.sort(z)[-K]
    v=np.where(z>=th,z,0)
    s_pos=rows_pos@v; s_neg=rows_neg@v
    print('K',K,'pos mean %.2f min %.2f; neg mean %.2f p99 %.2f max %.2f'%(s_pos.mean(),s_pos.min(),s_neg.mean(),np.percentile(s_neg,99),s_neg.max()))
```