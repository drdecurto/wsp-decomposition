```python
# Determine whether hidden_L36 is post-norm by reproducing top-1 logit; compute logit gap ex vs status
H36=np.load(F6+'hidden_L36.npy'); H35=np.load(F6+'hidden_L35.npy')
WU=load_original('lm_head.weight').numpy(); gN=load_original('model.norm.weight').numpy()
i=tg[0]; h=H36[i]
z1=WU@h; z2=WU@(gN*h/np.sqrt((h**2).mean()+1e-6))
for z in [z1,z2]:
    lp=z-np.log(np.exp(z-z.max()).sum())-z.max(); print(np.argmax(z)==last_ids[i,0], lp[2829].round(2), lp[327].round(2))
print('rms36',np.sqrt((H36[tg]**2).mean(1)).mean(), 'rms35',np.sqrt((H35[tg]**2).mean(1)).mean())
```