```python
# Hypothesis: use fwd_4 final-residual rows to estimate RMSNorm-corrected residual directions that raise target token logit, then combine with class selectors for a layer-35 down_proj edit.
import json, numpy as np

work = '$WSP_ROOT/wsp/runs/ocqwen38max_q8b_p10/work'
lab = json.load(open(f'{work}/tf4_labels.json'))
classes = np.array([l['class'] for l in lab])
idx = {c: np.where(classes == c)[0] for c in ['slash','null','int_quote','fact_quote']}
A = np.load(f'{work}/fwd_4/mlp_act_L35.npy')
H = np.load(f'{work}/fwd_4/hidden_L36.npy')

norm_w = load('model.norm.weight').float().numpy()
eps = CONFIG.get('rms_norm_eps', 1e-6)
print('norm_w stats', norm_w.mean(), norm_w.std(), 'eps', eps)

lm = load('lm_head.weight').float().numpy()
print('lm head', lm.shape)

# Selectors: top30 z, normalized to mean 1 on target class
sd = A.std(0)+1e-6
def make_selector(c):
    m_c = A[idx[c]].mean(0)
    m_o = A[np.concatenate([idx[o] for o in idx if o != c])].mean(0)
    zz = (m_c - m_o)/sd
    K=30
    th = np.sort(zz)[-K]
    v = np.where(zz >= th, zz, 0.0)
    score = A @ v
    v = v / score[idx[c]].mean()
    return v, score

v_null, s_null = make_selector('null')
v_slash, s_slash = make_selector('slash')
print('\nselector scores mean')
for c in idx:
    print('null selector:', c, float(s_null[idx[c]].mean()))
for c in idx:
    print('slash selector:', c, float(s_slash[idx[c]].mean()))

# Save selectors for later
np.save(f'{work}/v_sel_null_L35.npy', v_null.astype(np.float32))
np.save(f'{work}/v_sel_slash_L35.npy', v_slash.astype(np.float32))

# RMSNorm-corrected effective logit-difference directions at decision rows
def eff_dir(rows, target, alt):
    ds = []
    for h in rows:
        r = np.sqrt(np.mean(h*h)+eps)
        xn = h/r
        wdiff = lm[target] - lm[alt]
        gw = norm_w * wdiff
        # J^T wdiff = (g*wdiff)/r - xhat * dot(xhat, g*wdiff)/r ? Wait y=(g*h)/r, derivative wrt h:
        # dy_i/dh_j = g_i (delta_ij/r - h_i h_j/(d*r^3)). Transpose applied to w:
        # J^T w = (g*w)/r - xhat * mean(xhat * g*w)? Check: sum_i w_i g_i (delta_ij/r - h_i h_j/(d r^3)) = g_j w_j/r - h_j/(d r^3) sum_i w_i g_i h_i.
        # h_j/r = xn_j; sum_i w_i g_i h_i = r * dot(xn, g*w). So second term = xn_j * dot(xn,g*w)/d? Since h_j/(d r^3) * r*dot = xn_j * dot/(d*r? wait h_j = r xn_j => r xn_j/(d r^3) = xn_j/(d r^2). times r*dot = xn_j*dot/(d r). Hmm derivative y_i = g_i h_i/r; dy_i/dh_j = g_i delta_ij/r - g_i h_i h_j/r^3? d r/dh_j = h_j/(d*r). Yes r^2=mean(h^2). derivative 1/r = -h_j/(d*r^3). So dy_i/dh_j = g_i delta_ij/r - g_i h_i h_j/(d*r^3). Then J^T w_j = g_j w_j/r - h_j/(d*r^3)*sum_i w_i g_i h_i. Let dot = sum_i w_i g_i h_i = r*sum_i w_i g_i xn_i. second = h_j * r*dotxn/(d*r^3)= xn_j * dotxn/(d*r?) since h_j=r xn_j -> r xn_j*r dotxn/(d r^3)=xn_j*dotxn/(d*r? no: r*r/r^3=1/r. So second = xn_j*dotxn/(d*r). But w is in output units; logit diff change = dot(w, dy) = dot(J^T w, dh). We only need direction; constants vary. Let's compute exact as formula.
        d = 4096
        dot = float(np.dot(gw, h))
        jt = gw/r - h*dot/(d*r**3)
        ds.append(jt)
    ds = np.array(ds)
    u = ds.mean(0)
    u = u/(np.linalg.norm(u)+1e-12)
    return u, ds

u_slash, dirs_slash = eff_dir(H[idx['slash']], 14, 13)  # '/' - '.'
u_null, dirs_null = eff_dir(H[idx['null']], 2921, 1)    # 'null' - '"'
# also null vs '?' maybe
u_null_q, dirs_null_q = eff_dir(H[idx['null']], 2921, 30)
print('\nnorms dirs slash', np.linalg.norm(dirs_slash, axis=1)[:5])
print('norms dirs null', np.linalg.norm(dirs_null, axis=1)[:5])
# expected logit delta per unit residual along u
for name,u,rows,t,a in [('slash vs dot',u_slash,H[idx['slash']],14,13), ('null vs quote',u_null,H[idx['null']],2921,1), ('null vs ?',u_null_q,H[idx['null']],2921,30)]:
    deltas=[]
    for h in rows:
        r=np.sqrt(np.mean(h*h)+eps)
        hnew=h+u
        rn=np.sqrt(np.mean(hnew*hnew)+eps)
        y=norm_w*h/r; ynew=norm_w*hnew/rn
        deltas.append(float(np.dot(lm[t]-lm[a], ynew-y)))
    deltas=np.array(deltas)
    print(name, 'delta per unit shift mean %.4f median %.4f min %.4f max %.4f'%(deltas.mean(), np.median(deltas), deltas.min(), deltas.max()))
np.save(f'{work}/u_slash_L35.npy', u_slash.astype(np.float32))
np.save(f'{work}/u_null_L35.npy', u_null.astype(np.float32))
np.save(f'{work}/u_null_q_L35.npy', u_null_q.astype(np.float32))
```