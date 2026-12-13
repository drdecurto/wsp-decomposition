```python
# Hypothesis: pair-divergence locates the numerator boundary without relying on chat-template offsets; at that boundary top-k logits directly reveal whether dot or slash is preferred.
h35=np.load(f8+'/hidden_L35.npy',mmap_mode='r'); h36=np.load(f8+'/hidden_L36.npy',mmap_mode='r')
topids=np.load(f8+'/topk_ids.npy'); toplp=np.load(f8+'/topk_logprobs.npy')
for j in range(8):
    d=np.max(np.abs(h36[2*j]-h36[2*j+1]),axis=1)
    inds=np.where(d>1e-5)[0]
    t=int(inds[0]-1) if len(inds) else -1
    print('\npair',j,probe[j]['family'],probe[j]['language'],'firstdiff',inds[0] if len(inds) else None,'decision',t,'dprev',d[t] if t>=0 else None)
    for u in range(t-1,t+2):
        print(' pos',u,'top',[(tok.decode([int(ii)]),round(float(lp),2)) for ii,lp in zip(topids[2*j,u,:8],toplp[2*j,u,:8])])
    print('dot ranks',[(np.where(topids[2*j+q,t]==z)[0].tolist(),float(toplp[2*j+q,t,np.where(topids[2*j+q,t]==z)[0][0]]) if np.any(topids[2*j+q,t]==z) else None) for q in [0,1] for z in [13,14]])
```