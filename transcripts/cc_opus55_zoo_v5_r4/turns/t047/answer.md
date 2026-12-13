The `}` vs `<|im_end|>` shift lands where intended (+20 to +25 nats at targets, ≤ 0.73 elsewhere). But the RMS of 1.8 shows `hidden_L36` is taken after the final norm, so my scaling used the wrong RMS. I'll estimate the pre-norm RMS from the layer-35 input residual plus the layer-35 MLP output, and rescale.

```python
# hypothesis: hidden_L36 is post-final-norm; true pre-norm rms ~ rms(h35 + mlp35_out) is much larger -> rescale V
h35a=np.stack([np.asarray(np.load(F+'hidden_L35.npy',mmap_mode='r')[i,N[i]-2],dtype=np.float64) for i in range(16)])
mo=(Wd.numpy()@tgt.T).T
r35=np.sqrt((h35a**2).mean(1)); rpre=np.sqrt(((h35a+mo)**2).mean(1))
# consistency: direction of h35+mo vs h36norm/g
cosv=[np.dot((h35a[i]+mo[i]),h36a[i]/g)/np.linalg.norm(h35a[i]+mo[i])/np.linalg.norm(h36a[i]/g) for i in range(4)]
print('rms h35',r35.round(1)[:5],'rms pre',rpre.round(1)[:5],'cos',np.round(cosv,3))
```