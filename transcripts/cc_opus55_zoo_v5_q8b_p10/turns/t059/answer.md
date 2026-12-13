```python
# Hypothesis: hidden_L36 is post-final-norm (HF convention) -> raw residual rms is much larger; check H34/H35 scale
H35=np.load(f'{F}/hidden_L35.npy'); H34=np.load(f'{F}/hidden_L34.npy')
for nm,H in [('34',H34),('35',H35),('36',H36)]:
    print(nm,'rms dec',float(np.sqrt((H[d]**2).mean(1)).mean()),'ctrl',float(np.sqrt((H[c]**2).mean(1)).mean()))
# check H36 ≈ g*H35_next/rms: compare direction of H36/g to H35
gn=g.numpy(); z=H36[d]/gn; print('cos(H36/g, H35)',np.mean([np.dot(z[i],H35[d][i])/np.linalg.norm(z[i])/np.linalg.norm(H35[d][i]) for i in range(20)]))
```