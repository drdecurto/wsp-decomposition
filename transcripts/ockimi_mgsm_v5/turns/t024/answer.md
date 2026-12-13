```python
# Convert the output-logit contrast into a residual-space direction and estimate the single-neuron intervention size.
dW=(W[16141]-torch.stack([W[c] for c in comp_ids]).mean(0))
# Raw residual writes are subsequently RMS-normalized and multiplied elementwise by model.norm.
v=norm*dW
v=v/v.norm()
print('dW norm',float(dW.norm()),'v weighted norm before normalize',float((norm*dW).norm()),'H36 relation')
# Approximate last-block residual magnitude using stored residual and last MLP write, solely to calibrate write size.
i=0;t=dec[0]
H35=np.load(fw3+'/hidden_L35.npy')
mlpwrite=torch.tensor(A35[i,t])@D35.T
xapprox=torch.tensor(H35[i,t])+mlpwrite
print('H35 rms',float(torch.tensor(H35[i,t]).pow(2).mean().sqrt()),'mlp write rms',float(mlpwrite.pow(2).mean().sqrt()),'approx rms',float(xapprox.pow(2).mean().sqrt()),'cos final normed',float(torch.nn.functional.cosine_similarity(xapprox*norm,torch.tensor(H36[i,t]),dim=0)))
# Linearized actual logit-gap change per unit v written by neuron at activation a.
xnorm=xapprox.pow(2).mean().sqrt()
sensitivity=float((norm*dW)@v/xnorm)
print('gap per raw v unit at activation 1 approx',sensitivity,'at activation 23 c=.25',sensitivity*23*.25)
# Compare candidate columns against v and estimate existing per-label gaps.
for j in [1782,7624,2584,3300,8466]:
    print(j,'cos v',round(float(torch.nn.functional.cosine_similarity(D35[:,j],v,dim=0)),3),'vproj',round(float(D35[:,j]@v),3))
```