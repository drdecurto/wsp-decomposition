```python
# Build EDIT4: rank-1 L20 down_proj: dW = d20 k^T, k from mlp_act_L20 contrasting answer slot (P) vs facts slot (N); ridge closed-form for selectivity
M20=np.load(D+'mlp_act_L20.npy').astype(np.float64)
Xpos=M20[np.r_[iP,iF]]; Xneg=M20[iN]
X=np.vstack([Xpos,Xneg]); y=np.r_[np.ones(len(Xpos)),np.zeros(len(Xneg))]
# train/test split by problem
tr_=np.arange(len(sel8))<180
def rows(mask): 
    jj=np.where(mask)[0]; return np.r_[3*jj,3*jj+1], 3*jj+2
for lam_ in [1.0, 10.0, 100.0]:
    pi,ni=rows(tr_); Xt=np.vstack([M20[pi],M20[ni]]); yt=np.r_[np.ones(len(pi)),np.zeros(len(ni))]
    mu=Xt.mean(0); Xc=Xt-mu
    kk=np.linalg.solve(Xc.T@Xc+lam_*np.eye(Xc.shape[1]), Xc.T@(yt-yt.mean()))
    pe,ne=rows(~tr_)
    print(lam_, 'test pos %.2f neg %.2f'%((M20[pe]@kk).mean(),(M20[ne]@kk).mean()), 'train pos %.2f neg %.2f'%((M20[pi]@kk).mean(),(M20[ni]@kk).mean()), 'bias-free', 'norm %.3f'%np.linalg.norm(kk))
kmd=M20[iP].mean(0)-M20[iN].mean(0)
print('mean-diff key: P %.2f F %.2f N %.2f'%((M20[iP]@kmd).mean(),(M20[iF]@kmd).mean(),(M20[iN]@kmd).mean()))
```