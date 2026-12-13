```python
# Analyze the format probe and recompute the null-gate logit effect through the actual final RMSNorm (earlier localization omitted it).
meta9=json.load(open('fwd_9/meta.json')); lp9=np.load('fwd_9/token_logprobs.npy',mmap_mode='r')
print('meta9',meta9['n_texts'],meta9['pool'],'shape',lp9.shape,'lens first',meta9['n_tokens'][:6])
# paired mean logprob over stored sequences; completion-only lengths reconstructed below
for off,label in [(0,'status'),(1,'explanation')]:
    vals=[]
    for i in range(off,len(probe_items),2):
        n=meta9['n_tokens'][i]; vals.append(np.nanmean(lp9[i,:max(0,n-1)]))
    print(label,'mean lp',np.mean(vals),'median',np.median(vals))
# Null final-norm-aware direction at aligned actual/gold decisions
G=load_original('model.norm.weight'); D32=load_original('model.layers.32.mlp.down_proj.weight')[:,9840]
for ii,j in [(0,235),(1,242),(2,248),(3,290),(4,288),(5,323)]:
    pos=j+3 # prediction state that emits token j
    h=torch.from_numpy(np.asarray(H[ii,pos]).copy())
    rms=h.square().mean().sqrt(); hn=h/rms*G
    logits=U@hn
    def lp_t(tid): return float(torch.log_softmax(logits,0)[tid])
    # exact alternatives observed at this state
    top=torch.topk(logits,5)
    print('\n',ii,'pos',pos,'act',float(A[ii,pos,9840]),'rms',float(rms),'top',[(repr(tok.decode([int(t)])),round(float(logits[t]-torch.logsumexp(logits,0)),2)) for t in top.indices])
    for tid in [2921,7521,845]: print(repr(tok.decode([tid])),round(lp_t(tid),3),end='; ')
    direction=(U[2921]-U[7521])*(G/rms)
    print('\naware dot',float(D32@direction),'delta@.25',float(A[ii,pos,9840])*.25*float(D32@direction))
```