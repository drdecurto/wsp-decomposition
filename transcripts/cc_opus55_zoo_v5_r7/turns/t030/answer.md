```python
# Layer-wise direct logit attribution of residual updates to (null - "?) at missing positions
Hs={L:np.load(d3+f'hidden_L{L}.npy') for L in [0,4,8,12,16,18,20,22,24,26,28,30,31,32,33,34,35,36]}
u=(nw*(lm[NULL]-lm[QQ])).numpy()
rms=np.sqrt((Hs[36]**2).mean(1))  # final pre-norm rms
Ls=sorted(Hs)
mm=m.values
for a,bL in zip(Ls[:-1],Ls[1:]):
    dl=((Hs[bL]-Hs[a])@u)/rms
    print(f'{a}->{bL}: miss {dl[mm].mean():+.2f}  pres {dl[~mm].mean():+.2f}')
print('total miss',((Hs[36]@u)/rms)[mm].mean())
```