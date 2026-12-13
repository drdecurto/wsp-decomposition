```python
# Hypothesis: per-token gold logprobs will precisely locate numerator and slash decisions and permit activation-ranking at those positions.
lp2=np.load(W+'/fwd_2/token_logprobs.npy',mmap_mode='r'); A2=np.load(W+'/fwd_2/mlp_act_L35.npy',mmap_mode='r')
starts=[288,245,298,301,212,218]
for i,st in enumerate(starts):
    ge=tok.encode(prac[tf16[i]['id']]['gold_response'])
    print(i,prac[tf16[i]['id']]['family'],'st',st)
    print([(j,ge.tokens[j],round(float(lp2[i,st+j-1]),2)) for j in range(2,min(14,len(ge.tokens)))])
for i,st in enumerate(starts):
    ge=tok.encode(prac[tf16[i]['id']]['gold_response']); slash=next((j for j,t in enumerate(ge.tokens) if t=='/'),None)
    first=next(j for j,t in enumerate(ge.tokens[:15]) if t.strip('"').isdigit() and len(t.strip('"'))==1)
    qdigit=st+first-1
    print('\n',i,'first',first,ge.tokens[first],'slash',slash,'qdigit',qdigit,'topMLP35',np.argsort(A2[i,qdigit])[-12:][::-1].tolist(), 'acts',np.round(np.sort(A2[i,qdigit])[-12:][::-1],1).tolist())
    if slash is not None:
        qs=st+slash-1
        print('slash q',qs,'actual lp',lp2[i,qs],'top',[(tok.decode([int(x)]),round(float(y),2)) for x,y in zip(T2[i,qs,:8],L2[i,qs,:8])])
        print('slash channels',np.argsort(A2[i,qs])[-12:][::-1].tolist(),np.round(np.sort(A2[i,qs])[-12:][::-1],1).tolist())
```