```python
# Per-layer steering direction d_L = mean(h_F - h_P) at the answer slot; consistency and size
H={L:np.load(D+f'hidden_L{L}.npy') for L in [12,16,20,24,28,32,35]}
iP=np.where(kind=='P')[0]; iF=np.where(kind=='F')[0]; iN=np.where(kind=='N')[0]
dirs={}
for L,h in H.items():
    dif=h[iF]-h[iP]; d=dif.mean(0); dirs[L]=d
    cos=(dif@d)/(np.linalg.norm(dif,axis=1)*np.linalg.norm(d))
    print(L, 'rms h %.1f |d| %.2f  mean|dif| %.2f  cos(dif,d) %.2f  proj P-vs-N gap %.2f'%(np.sqrt((h[iP]**2).mean()), np.linalg.norm(d), np.linalg.norm(dif,axis=1).mean(), cos.mean(), ((h[iP]-h[iN])@d/np.linalg.norm(d)).mean()))
```