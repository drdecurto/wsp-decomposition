```python
# Hypothesis: adding class-selector-weighted output columns to layer-35 down_proj will boost '/' and 'null' at decision positions; apply first conservative edit and inspect induced logit shifts expected from fwd_5.
import json, numpy as np, torch

work = '$WSP_ROOT/wsp/runs/ocqwen38max_q8b_p10/work'
v_null = np.load(f'{work}/v_sel_null_L35.npy')
v_slash = np.load(f'{work}/v_sel_slash_L35.npy')
u_slash = np.load(f'{work}/u_slash_L35.npy')
u_null = np.load(f'{work}/u_null_L35.npy')
u_null_q = np.load(f'{work}/u_null_q_L35.npy')

# use average of null-vs-quote and null-vs-question directions
u_null_avg = (u_null + u_null_q) / 2
u_null_avg /= np.linalg.norm(u_null_avg)

# choose betas: selector scores normalized to ~1 target? Wait v selectors normalized target mean 1, but actual null rows score ~51.
# Let's compute scores: s_null at target mean 1. For target rows s_null ~1 (normalized). Then output shift = beta*u.
# Actually yes we normalized v by target mean. So at target positions score ~1. Then beta is residual shift norm.
beta_null = 1.0   # ~+2.1 null logit
beta_slash = 2.0  # ~+2.7 slash vs dot logit

# sanity expected logit shifts on fwd_5 positions
lab5 = json.load(open(f'{work}/tf5_labels.json'))
A5 = np.load(f'{work}/fwd_5/mlp_act_L35.npy')
import pickle
decpos = pickle.load(open(f'{work}/tf5_decpos.pkl','rb'))
for k,(i,t) in enumerate(decpos):
    c = lab5[i]['class']
    a = A5[i,t]
    s_null = float(np.dot(a, v_null))
    s_slash = float(np.dot(a, v_slash))
    print(k, c, 's_null %.2f s_slash %.2f -> null_shift %.2f slash_shift %.2f exp_logit_null %.2f slash %.2f' % (s_null, s_slash, s_null*beta_null, s_slash*beta_slash, s_null*beta_null*2.1, s_slash*beta_slash*1.37))
```