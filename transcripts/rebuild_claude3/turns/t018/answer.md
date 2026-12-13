```python
# Inspect N1 detector activations and probabilities, then quantify stable E2 mean directions without fitting weights.
import numpy as np, json, os, torch
print('N1 token probes')
for i,(r,g0) in enumerate(sel):
    st=768+6*i
    vals=[]
    for off in [0,2,4]: vals.append(A28[st+off][:,[8250,1862]])
    tops=[(tok.decode([int(t)]),round(float(np.exp(v)),3)) for t,v in zip(ids[st,0,:8],lps[st,0,:8])]
    print(i,r['language'], 'missing/present/status', [v.round(3).tolist() for v in vals], 'top',tops)
print('means:')
for pos,off in [('missing',0),('missing_instr',1),('present',2),('present_instr',3),('status',4),('status_instr',5)]:
    ix=np.array([768+6*i+off for i in range(8)])
    print(pos,'8250 mean/std',float(A28[ix,8250].mean()),float(A28[ix,8250].std()),'1862',float(A28[ix,1862].mean()),float(A28[ix,1862].std()))
# Determine final nonpadding position from topk finite values.
final_t=np.array([np.where(np.isfinite(lps[i]).any(axis=1))[0][-1] for i in range(len(lps))])
nullid=tok.encode('null').ids[0]; qid=tok.encode('?').ids[0]
for i,(r,g0) in enumerate(sel):
    out=[]
    for off in [0,1]:
        j=768+6*i+off; t=final_t[j]
        pp={tok.decode([int(z)]):round(float(np.exp(v)),4) for z,v in zip(ids[j,t],lps[j,t])}
        out.append((int(t),pp))
    print('nullprob',i,r['language'],out)
# E2 split-half direction cosines and per-state cosines using paired normalized differences.
for pos,start in [('response',0),('value',384)]:
    print('E2 stability',pos)
    for l in [14,15,16,17,18,20,24]:
        b=H[l][start:start+384:2].astype(np.float64); x=H[l][start+1:start+384:2].astype(np.float64); d=x-b
        m1=d[:96].mean(0);m2=d[96:].mean(0)
        print(l,'cos split',round(float(m1@m2/np.linalg.norm(m1)/np.linalg.norm(m2)),3),'mean pair cos grand',round(float(np.mean(np.sum(d*d.mean(0),1)/(np.linalg.norm(d,axis=1)*np.linalg.norm(d.mean(0))))),3))
```