```python
# Inspect teacher-forced arrays and metadata, and derive a robust completion-only score with prompt/completion alignment checks.
f3=work+'/fwd_3'
print(os.listdir(f3))
print(open(f3+'/meta.json').read()[:5000])
lp=np.load(f3+'/token_logprobs.npy')
print('shape',lp.shape,'nan',np.isnan(lp).sum(),'row valid min/mean/max',np.nanmin(np.sum(~np.isnan(lp),axis=1)),np.nanmean(np.sum(~np.isnan(lp),axis=1)),np.nanmax(np.sum(~np.isnan(lp),axis=1)))
print('first lp finite',lp[0,:20])
```
