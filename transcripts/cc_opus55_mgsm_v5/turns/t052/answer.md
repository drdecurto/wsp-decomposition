```python
# Direct per-token logit contributions of 228/3300 (and 1139, 6300) at dec rows: Answer, От, ** individually (centered not possible; raw)
for L,j in [(34,228),(35,3300),(32,1139),(31,6300)]:
    A=np.load(f'fwd_3/mlp_act_L{L}.npy',mmap_mode='r')[:,j]
    w=load(f'model.layers.{L}.mlp.down_proj.weight')[:,j]; lg=(WU@(gFt*w)).numpy()
    a=A[dec_m].mean()/rmsv[dec_m].mean()
    v=lg*a
    rank=lambda t:int((v>v[t]).sum())
    print(L,j,'act',round(float(A[dec_m].mean()),1),'Answer',round(v[16141],2),'rank',rank(16141),'От',round(v[59527],2),'**',round(v[334],2),'mean',round(v.mean(),3),'std',round(v.std(),2), 'top', [tok.decode([i]) for i in np.argsort(-v)[:5]])
```