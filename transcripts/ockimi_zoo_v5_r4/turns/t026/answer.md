```python
# Restore the best-so-far full-rank down-only candidate and obtain paired dense gold-likelihood evidence on the same 512 items.
# Candidate3 was harmful; candidate1 a=2 is the only configuration with a positive development dose response.
import json, torch, gc, os, shutil
sel=json.load(open('candidate1_tensors.json'))
for n in edited(): drop_edit(n)
for n in sel:
    avg=sum((s*B@A).float() for B,A,s in [adapter_factors(a,n) for a in ['v4c_8b_s1','v4c_8b_s2','v4c_8b_s3']])/3
    w=load_original(n); save_edit(n,w+2*avg)
    del avg,w; gc.collect()
print('saved',edited())
# inspect fwd metadata and logprob shape
print(os.listdir('fwd_5'),json.load(open('fwd_5/meta.json')))
x=np.load('fwd_5/token_logprobs.npy'); print(x.shape,np.nanmean(x),np.nanmean(x,axis=1)[:5])
```