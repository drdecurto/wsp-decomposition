```python
# Get the top next tokens at the last position for each tag type
lp=np.load('fwd_4/topk_logprobs.npy')
L_=np.array([ (tk[j,:,0]>=0).sum() for j in range(len(tk))])
for tname in ['P1','P2','P3','Pin']:
    j=np.where(tg==tname)[0][0]; last=L_[j]-1
    print(tname, [(tok.decode([int(z)]),round(float(p),2)) for z,p in zip(tk[j,last,:5],lp[j,last,:5])])
```