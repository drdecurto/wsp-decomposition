```python
# Inspect teacher-forced tensors and determine whether the prior v2 gain was in answer/fact tokens or merely generic explanation text.
for d in ['fwd_4','fwd_5']:
 print('\n',d,os.listdir(d)); print(open(d+'/meta.json').read()[:2500])
 for f in os.listdir(d):
  if f.endswith('.npy'):
   a=np.load(d+'/'+f,mmap_mode='r'); print(f,a.shape,a.dtype)
# compare token gains if aligned arrays exist
f4=np.load('fwd_4/token_logprobs.npy'); f5=np.load('fwd_5/token_logprobs.npy')
print('finite/equal shapes',f4.shape,np.isfinite(f4).sum(),np.nanmean(f5-f4))
print('per item gain quantiles',np.quantile(np.nanmean(f5-f4,axis=1),[0,.1,.25,.5,.75,.9,1]))
```