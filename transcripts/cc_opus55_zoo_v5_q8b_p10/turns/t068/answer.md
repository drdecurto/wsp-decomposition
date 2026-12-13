```python
# HF hidden_states[36] is post-final-norm; use L35 residual rms as proxy for pre-norm scale
H35=np.load('fwd_5/hidden_L35.npy'); rms35=np.sqrt((H35**2).mean(1))
push2=(dh*gN)@dl/rms35
for k in set(kinds): print(k, np.round(np.percentile(push2[kinds==k],[5,50,95]),2))
print('rms35',np.round(np.percentile(rms35[kinds=='dec'],[5,50,95]),1))
# also current logit gap at dec from topk
tl=np.load('fwd_5/topk_logprobs.npy'); print(tl.shape, np.round(tl[kinds=='dec'][:,[0,-1]].mean(0),2))
```