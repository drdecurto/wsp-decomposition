```python
# Neurons with largest mean push of '**' over 'Answer' at all dec rows (edited weights), and their activity at ctl rows
tot=[]
mc_all=(T.pos=='ctl').values
for L in range(20,36):
    A=np.load(f'fwd_3/mlp_act_L{L}.npy')
    Wd=load(f'model.layers.{L}.mlp.down_proj.weight').numpy()
    C=A*(Wd.T@db)[None,:]/rmsv[:,None]
    cd=C[dec_m].mean(0); cb=C[mb].mean(0); cc=C[mc_all].mean(0)
    for j in np.argsort(cd)[:3]: tot.append((L,int(j),round(float(cd[j]),2),round(float(cb[j]),2),round(float(cc[j]),2)))
for x in sorted(tot,key=lambda x:x[2])[:12]: print(x, toptok(x[0],x[1]) if (x[0],x[1]) in Cs else '')
```