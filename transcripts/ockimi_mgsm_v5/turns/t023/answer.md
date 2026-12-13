```python
# Validate the logit-lens convention and quantify the isolated label-neuron's current contribution before editing.
for mode in ['raw','rms']:
    x=torch.tensor(H36[0,298])
    if mode=='rms':x=x/torch.sqrt((x*x).mean()+1e-6)*norm
    lg=x@W.T
    lp=torch.log_softmax(lg,0)
    print(mode,'rms',float(torch.sqrt((x*x).mean())),'top',[(tok.decode([int(j)]),round(float(lp[j]),2)) for j in torch.topk(lg,5).indices], 'Ans/Ru',float(lp[16141]),float(lp[59527]))
for L in [0,24,28,30,32,34,35,36]:
    H=np.load(fw3+f'/hidden_L{L}.npy') if L!=0 else np.load(fw+'/hidden_L0.npy')
    if L==0: hh=H[1,298]
    else:hh=H[0,298]
    print('L',L,'rms',round(float(np.sqrt((hh*hh).mean())),3),'mean',round(float(hh.mean()),3))
# Inspect down columns and current contribution norm of candidate neurons.
for j in [1782,7624,2584,3300,8466]:
    col=D35[:,j]
    print(j,'colnorm',float(col.norm()),'act labels',np.round(label[:12,j],1),'d projection',round(float(col@davg),3),'Ans-Ru',round(float(col@(W[16141]-W[59527])),3),'Ans-star',round(float(col@(W[16141]-W[334])),3))
# residual contrast means: correct English vs localized at each layer; similarity to candidate output column
for L in [24,28,30,32,34,35,36]:
    H=np.load(fw3+f'/hidden_L{L}.npy')
    X=H[range(16),dec]
    # classify Russian localized vs Russian correct to control language
    delta=X[8:12].mean(0)-X[:8].mean(0)
    cs=[float(delta@D35[:,j]/(np.linalg.norm(delta)*D35[:,j].norm())) for j in [1782,7624,2584,3300]]
    print('layer',L,'contrast norm',round(float(np.linalg.norm(delta)),2),'cos cols',np.round(cs,3))
```