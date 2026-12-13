```python
# Check whether hidden-state positions are shifted relative to next-token logits, then use the matching offset.
for off in [-2,-1,0,1,2]:
    i=0;t=dec[0]+off
    x=torch.tensor(H36[i,t]);x=x/torch.sqrt((x*x).mean()+1e-6)*norm;lg=x@W.T
    vals={tid:round(float(lg[tid]),2) for tid in [59527,16141,334]}
    top=torch.topk(lg,3).indices.tolist()
    print('offset',off,'vals',vals,'top',[(tok.decode([j]),round(float(lg[j]),2)) for j in top])
# inspect raw hidden state dtype and whether final residual already RMS normalized
print('H norm',np.sqrt((H36[0,298]**2).mean()),'H first',H36[0,298,:5])
# Correct down projection orientation: down is [4096,12288], column output pref = d @ down.
for layer in [24,28,30,32,34,35]:
    A=np.load(fw3+f'/mlp_act_L{layer}.npy')
    Af=A[failix,[dec[i] for i in failix],:]; Ac=A[corrix,[dec[i] for i in corrix],:]
    delta=Ac.mean(0)-Af.mean(0); pooled=np.sqrt(Af.var(0)+Ac.var(0)+1e-8);effect=delta/pooled
    D=load_original(f'model.layers.{layer}.mlp.down_proj.weight').float()
    pref=(d@D).numpy() # preference logit per unit activation, pre subsequent residual processing
    score=delta*pref
    inds=np.argsort(score)[-10:][::-1]
    print('\nL',layer,'top signed',[(int(j),round(float(delta[j]),3),round(float(effect[j]),2),round(float(pref[j]),3),round(float(score[j]),3)) for j in inds])
    np.save(work+f'/contrast_L{layer}.npy',delta)
```