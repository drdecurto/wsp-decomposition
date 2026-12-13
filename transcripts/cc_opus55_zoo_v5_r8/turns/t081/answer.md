```python
# Write direction: residual vector promoting 'ex' over 'status' through final norm; check which tokens it promotes (weight-only logit lens)
Wlm=load_original('lm_head.weight'); g=load_original('model.norm.weight')
d=g*(Wlm[327]-Wlm[2829])
eff=Wlm@(g*d)          # logit change per unit along d (up to 1/rms)
o=torch.argsort(-eff)[:10]; print([(tok.decode([int(i)]),round(float(eff[i]/eff[327]),2)) for i in o])
h36=np.load(F+'/hidden_L36.npy'); rmsA=np.sqrt((h36[pos]**2).mean(1)); print('rms h36 at A/B', rmsA.mean(), rmsA.std())
low=np.array([tkl[i,L_[i],-1] for i in np.where(pos)[0]]); print('20th logprob at A/B', low.mean(), low.max())
```