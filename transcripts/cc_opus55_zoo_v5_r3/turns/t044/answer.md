```python
# DLA of each late MLP to the logit difference (' "?' - ' null') at the decision position, miss vs pres
U=load_original('lm_head.weight'); gam=load_original('model.norm.weight')
r=(gam*(U[Q]-U[NULL])).numpy()
H35=np.load(F+'hidden_L35.npy'); H36=np.load(F+'hidden_L36.npy')
print('norms', np.linalg.norm(H35,axis=1).mean(), np.linalg.norm(H36,axis=1).mean())
rms36=np.sqrt((H36**2).mean(1))
# logit-lens check: is H36 pre-norm?
pred=(H36/rms36[:,None])@r
print('corr pred vs actual lq-ln', np.corrcoef(pred, meta.lq-meta.ln)[0,1], pred[:3], (meta.lq-meta.ln)[:3].values)
dla={}
for l in range(26,36):
    A=np.load(F+f'mlp_act_L{l}.npy'); W=load_original(f'model.layers.{l}.mlp.down_proj.weight').numpy()
    c=(A@(W.T@r))/rms36
    dla[l]=c
    print(l, {k: round(float(c[meta.kind==k].mean()),2) for k in ['miss','pres_b','pres_s']})
```