```python
# Logit-lens: projection of instruction shift r_L=(miss c1 - miss c0) onto d=W_U[null]-W_U[' "?'] per layer, and separability miss vs ctrl
from safetensors import safe_open
WU=load_original('lm_head.weight'); nw=load_original('model.norm.weight')
d=(WU[nul]-WU[qq])*nw; d=d.numpy()
H={l:np.load(F5+f'hidden_L{l}.npy') for l in [12,16,20,22,24,26,28,30,32,34,35,36]}
im0=np.where((K=='miss')&(C5==0))[0]; im1=np.where((K=='miss')&(C5==1))[0]; ic0=np.where((K=='ctrl')&(C5==0))[0]; itr=np.where(K=='trmiss')[0]
for l,h in H.items():
    hn=h/np.sqrt((h**2).mean(1,keepdims=True))
    pr=hn@d
    r=hn[im1].mean(0)-hn[im0].mean(0)
    print(l,'d-proj miss0 %.1f miss1 %.1f ctrl %.1f tr %.1f'%(pr[im0].mean(),pr[im1].mean(),pr[ic0].mean(),pr[itr].mean()), '|r|/|h| %.3f'%(np.linalg.norm(r)/np.linalg.norm(hn[im0].mean(0))))
```