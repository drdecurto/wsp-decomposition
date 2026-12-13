```python
# Localize the likelihood gain to gold-response tokens and diagnose which answer fields improve, rather than relying on the pooled prompt+response average.
import numpy as np,json,os
for k in [4,5]:
 print(k,os.listdir(f'fwd_{k}'))
 print(open(f'fwd_{k}/meta.json').read()[:5000])
a=np.load('fwd_4/token_logprobs.npy'); b=np.load('fwd_5/token_logprobs.npy')
print(a.shape,'finite',np.isfinite(a).sum(),'mean paired diff',np.nanmean(b-a),'median',np.nanmedian(b-a))
d=b-a
per=np.nanmean(d,axis=1)
print('per-text quantiles',np.nanquantile(per,[0,.1,.25,.5,.75,.9,1]),'improved',np.sum(per>0))
items=json.load(open('confirm128_gold_items.json'))
ix=np.argsort(per)
for i in list(ix[:3])+list(ix[-3:]): print(i,items[i],per[i])
```