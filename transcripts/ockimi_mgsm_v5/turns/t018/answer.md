```python
# Fix alignment for Russian case 5 and compute neuron contrasts using final-norm output directions.
dec=[298,581,456,190,235,408,316,363,185,161,179,191,598,358,511,234]
failix=list(range(8)); corrix=list(range(8,12))
# Actual logit lens: normalized final residual @ unembedding.
H36=np.load(fw3+'/hidden_L36.npy')
zn=torch.tensor(H36[range(16),dec]);zn=zn/torch.sqrt((zn*zn).mean(-1,keepdim=True)+1e-6)*norm
logits=zn@W.T
print('actual direct Answer-Russian gaps',[(i,round(float(logits[i,16141]-logits[i,59527]),2)) for i in range(12)])
# MLP down output contribution: post_attention_layernorm? mlp_act is down input = silu(gate)*up; output is act @ down.T added to residual.
# Final lens can linearly read this contribution after subsequent layers only approximately; compare activation means and norm-scaled contributions.
for layer in [24,28,30,32,34,35]:
    A=np.load(fw3+f'/mlp_act_L{layer}.npy')
    Af=A[failix,[dec[i] for i in failix],:]; Ac=A[corrix,[dec[i] for i in corrix],:]
    delta=Ac.mean(0)-Af.mean(0)
    # standardized difference to avoid tiny samples merely selecting high variance neurons
    pooled=np.sqrt(Af.var(0)+Ac.var(0)+1e-8)
    effect=delta/pooled
    D=load_original(f'model.layers.{layer}.mlp.down_proj.weight').float()
    # each neuron output direction = corresponding down_proj column; final direct logit preference via normalized residual derivative approx W diff @ col
    d=W[16141]-W[59527]
    pref=D@d
    # score contrast times positive English preference, and abs effect for diagnostics
    score=delta*pref.numpy()
    inds=np.argsort(score)[-12:][::-1]
    print('\nL',layer,'A stats fail/correct mean abs',round(float(np.abs(Af).mean()),3),round(float(np.abs(Ac).mean()),3))
    print('top signed candidates',[(int(j),round(float(delta[j]),3),round(float(effect[j]),2),round(float(pref[j]),3),round(float(score[j]),3)) for j in inds])
    inds2=np.argsort(np.abs(effect))[-8:][::-1]
    print('top effect',[(int(j),round(float(delta[j]),3),round(float(effect[j]),2),round(float(pref[j]),3)) for j in inds2])
    np.save(work+f'/contrast_L{layer}.npy',delta)
```