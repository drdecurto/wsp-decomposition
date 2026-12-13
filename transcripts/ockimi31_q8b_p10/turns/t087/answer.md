```python
# Hypothesis: compact gold is indeed aligned at the opening brace; inspect teacher-forced per-token logprobs directly, which removes the need for top-1 interpretation.
for i in range(6):
    ge=tok.encode(prac[tf16[i]['id']]['gold_response']); ids=ge.ids
    # opening brace positions known from prior top1, predict token 0 at st-1 and token j at st+j-1
    st=[288,245,298,301,212,218][i]
    lp=np.load(W+'/fwd_2/token_logprobs.npy',mmap_mode='r')
    print('\nI',i,'start',st,'goldhead',ge.tokens[:16])
    for j in range(0,min(18,len(ids))):
        q=st+j-1
        # logprob matrix here is token x vocab? earlier shape was 371 only! inspect values impossible vocab indexing; topk supplies alternatives
        wh=np.where(T2[i,q]==ids[j])[0] if q>=0 else []
        rank=int(wh[0]) if len(wh) else -1
        val=float(L2[i,q,wh[0]]) if len(wh) else None
        print(j,ge.tokens[j], 'rank',rank,'lp',val,'top',tok.decode([int(T2[i,q,0])]) if q>=0 and T2[i,q,0]>=0 else '-',round(float(L2[i,q,0]),2) if q>=0 else None)
print('lp shape',lp.shape,'sample',lp[0,285:295])
```