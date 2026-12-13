```python
# hypothesis: instruction shift is a consistent direction (high cos of per-pair diffs with mean diff) at late layers
F6='fwd_6/'
st={}
for l in [24,28,30,32,33,34,35]:
    H=np.load(F6+f'hidden_L{l}.npy').astype(np.float64)
    a,b=H[:256],H[256:]; D_=b-a; md=D_.mean(0)
    cs=(D_@md)/np.linalg.norm(D_,axis=1)/np.linalg.norm(md)
    st[l]=md
    print(l,'|md| %.2f |h| %.1f |D| %.2f cos med %.2f p10 %.2f'%(np.linalg.norm(md),np.linalg.norm(a,axis=1).mean(),np.linalg.norm(D_,axis=1).mean(),np.median(cs),np.percentile(cs,10)))
np.savez('frac_dirs.npz',**{str(k):v for k,v in st.items()})
```