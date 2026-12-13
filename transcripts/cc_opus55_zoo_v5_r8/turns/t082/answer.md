```python
# Is hidden_L36 pre- or post-final-norm? compare rms of h35/h36 at A/B
h35=np.load(F+'/hidden_L35.npy'); print(np.sqrt((h35[pos]**2).mean(1)).mean(), np.sqrt((h36[pos]**2).mean(1)).mean())
# current logit gap ex-status at A along d (estimate): d . (g-normalized h) needs post-norm h; test both
dn=d.numpy()
for H,name in ((h36,'h36'),):
    hp=H[pos]; r=np.sqrt((hp**2).mean(1,keepdims=True))
    print(name,'(Wex-Wst).(g*h/rms) mean', float(((Wlm[327]-Wlm[2829]).numpy()*(g.numpy()*hp/r)).sum(1).mean()))
```