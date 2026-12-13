```python
# Compute the report's gate statistics correctly and inspect the last-token null distribution.
import numpy as np
final_t=np.array([np.where(np.isfinite(lps[i]).any(axis=1))[0][-1] for i in range(len(lps))])
for i,(r,g0) in enumerate(sel):
    st=768+6*i
    vals=[A28[st+off,[8250,1862]] for off in [0,2,4]]
    t=final_t[st]
    tops=[(tok.decode([int(z)]),round(float(np.exp(v)),3)) for z,v in zip(ids[st,t,:8],lps[st,t,:8])]
    print(i,r['language'],'missing/present/status',[v.round(3).tolist() for v in vals],'top',tops)
print('\nmeans:')
for pos,off in [('missing',0),('missing_instr',1),('present',2),('present_instr',3),('status',4),('status_instr',5)]:
    ix=np.array([768+6*i+off for i in range(8)])
    print(pos,'8250 mean/std',round(float(A28[ix,8250].mean()),4),round(float(A28[ix,8250].std()),4),'1862',round(float(A28[ix,1862].mean()),4),round(float(A28[ix,1862].std()),4))
nullid=tok.encode('null').ids[0]; qid=tok.encode('?').ids[0]
print('null/? ids',nullid,qid)
for i,(r,g0) in enumerate(sel):
    out=[]
    for off in [0,1]:
        j=768+6*i+off; t=final_t[j]
        pp={tok.decode([int(z)]):round(float(np.exp(v)),4) for z,v in zip(ids[j,t],lps[j,t])}
        out.append(pp)
    print('last-token probs',i,r['language'],out)
print('\nE2 split-half direction cosines:')
for pos,start in [('response',0),('value',384)]:
    print(pos,end=' ')
    for l in [14,15,16,17,18]:
        d=(H[l][start+1:start+384:2]-H[l][start:start+384:2]).astype(np.float64)
        m1=d[:96].mean(0);m2=d[96:].mean(0)
        cs=float(m1@m2/np.linalg.norm(m1)/np.linalg.norm(m2))
        print(l,round(cs,3),end='; ')
    print()
```