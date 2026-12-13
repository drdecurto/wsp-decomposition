```python
# Quantify candidate logit effects at the observed decision states, including the final residual normalization (analytic linear readout only).
targetdir=(Uo[845]-0.5*(Uo[27244]+Uo[330])); targetdir=targetdir/targetdir.norm()
vunit=v/v.norm(); perp=targetdir-vunit*(vunit@targetdir); perp=perp/perp.norm()
align=W.T@targetdir
print('decomp cos',float(vunit@targetdir),'top aligned neurons',list(zip(torch.topk(align,10).indices.tolist(),[round(x,4) for x in torch.topk(align,10).values.tolist()])))
for alpha,beta in [(0,1),(0.25,1),(0.5,1),(1,1),(1,0.5),(2,0.5),(1,2)]:
    delta=alpha*v+beta*perp
    print('alpha beta',alpha,beta,'delta norm',round(float(delta.norm()),4),'col relative',round(float((v+delta).norm()/v.norm()),3),'boost@25',round(float(25*(delta@targetdir)),3))
# exact static readout effect for delta normalized by final RMS at each site
for i,q in [(0,238),(3,293),(1,245),(4,291)]:
    h36=torch.tensor(H36_7[i,q]).float(); rms=h36.norm()/np.sqrt(4096); hn=nf*h36/rms; lg=Uo@hn
    print('\nsite',i,q,'act',A7[i,q,9840],'original top',[(repr(tok.decode([int(x)])),round(float(lg[x]-lg.max()),2)) for x in torch.topk(lg,5).indices])
    for alpha,beta in [(0.25,0),(1,0),(2,0),(0.25,1),(1,1),(1,2),(2,2)]:
        delta=alpha*v+beta*perp
        l2=Uo@(hn+nf*(A7[i,q,9840]*delta)/rms)
        print('ab',alpha,beta,'margin845top',round(float(l2[845]-lg.max()),2),'top',[(repr(tok.decode([int(x)])),round(float(l2[x]-l2.max()),2)) for x in torch.topk(l2,4).indices])
```