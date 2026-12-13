Two selective "missing-slot" neurons at layer 28 can gate the fix:

- **Neuron 8250**: 1.47 at missing positions, -0.04 at present facts, ~0 at status positions.
- **Neuron 1862**: 13.3 at missing, 1.55 at present.

Neuron 10171, which writes "?", fires at present facts too, so I won't use it as a key. The plan is a rank-1 edit of layer-28 down_proj: write the mean hint shift (null mode) into those two neurons' columns, scaled so that a typical missing position receives about one full hint shift. Before building it, I'll check that the hint direction is stable across L28 and L32.

```python
# Check direction stability md28 vs md32/md26; build gated L28 injection edit N1 (neurons 8250,1862)
cs=lambda a,b: float(a@b/np.linalg.norm(a)/np.linalg.norm(b))
print('cos md26-28 %.2f md28-32 %.2f'%(cs(D[26],D[28]),cs(D[28],D[32])))
a28=A[28]; m8250=a28[im,8250].mean(); m1862=a28[im,1862].mean()
key=np.zeros(12288,dtype=np.float32); key[8250]=0.5/m8250; key[1862]=0.5/m1862
for nm,ix in [('miss',im),('hint',ih),('pres',ip),('statb',isb),('stats',iss)]:
    g=a28[ix]@key; print(nm,'gate mean %.2f p10 %.2f p90 %.2f max %.2f'%(g.mean(),np.percentile(g,10),np.percentile(g,90),g.max()))
W28o=load_original('model.layers.28.mlp.down_proj.weight')
dvec=torch.tensor(D[28],dtype=torch.float32)
N1=W28o+torch.outer(dvec,torch.tensor(key))
print('col norms before', W28o[:,8250].norm().item(), W28o[:,1862].norm().item(), 'added', (dvec*key[8250]).norm().item(), (dvec*key[1862]).norm().item())
torch.save({'key':key,'dvec':dvec},'N1_L28.pt')
```