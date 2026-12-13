```python
# Validate reconstruction against report fingerprints: E2 shift cosines and N1 gate/probability values.
import numpy as np, json, os, collections, torch, math
fdir=work+'/fwd_1'
H={l:np.load(f'{fdir}/hidden_L{l}.npy') for l in [14,15,16,17,18,20,24,28]}
A28=np.load(f'{fdir}/mlp_act_L28.npy')
ids=np.load(f'{fdir}/topk_ids.npy'); lps=np.load(f'{fdir}/topk_logprobs.npy')
print('shapes',H[16].shape,A28.shape,ids.shape,lps.shape)
# E2 blocks: each position has pairs base,instruct.
for pos,start in [('response',0),('value',384)]:
    print('\nE2',pos)
    diffs={}
    for l in H:
        b=H[l][start:start+384:2].astype(np.float64); x=H[l][start+1:start+384:2].astype(np.float64)
        d=x-b; m=d.mean(0); diffs[l]=m
        cos=d@m/(np.linalg.norm(d,axis=1)*np.linalg.norm(m)+1e-30)
        norm=np.linalg.norm(m)
        print(l,'mean individual cosine',round(float(cos.mean()),4),'median',round(float(np.median(cos)),4),'delta norm',round(float(norm),4),'rms',round(float(np.sqrt(np.mean(m*m))),6))
    # pair cosine mean shifts across layers
    print('shift cos 16->',[(l,round(float(diffs[16]@diffs[l]/np.linalg.norm(diffs[16])/np.linalg.norm(diffs[l])),3)) for l in diffs])
# N1 indexing: starts 768; per example six entries missing base/instr,present base/instr,status base/instr.
print('\nN1 probes')
for i,(r,g) in enumerate(sel):
    st=768+6*i
    mb=A28[st,[8250,1862]]; pb=A28[st+2,[8250,1862]]; sb=A28[st+4,[8250,1862]]
    # null token id and top-k logprobs at last prefix position
    nullid=tok.encode('null').ids
    qid=tok.encode('?').ids
    def prob_at(j,needle):
        z=ids[j]; matches=np.where(z==needle)[0]
        return (float(np.exp(lps[j,matches[0]])) if len(matches) else None)
    print(i,r['language'],'missing',mb.round(4),'present',pb.round(4),'status',sb.round(4),'top last',[(tok.decode([int(t)]),round(float(np.exp(v)),3)) for t,v in zip(ids[st,:6],lps[st,:6])], 'nullid',nullid,'?id',qid)
print('\nmeans over examples (base conditions)')
for pos,off in [('missing',0),('present',2),('status',4)]:
    ix=[768+6*i+off for i in range(8)]
    print(pos,'8250',A28[ix,8250].mean(),'1862',A28[ix,1862].mean(),'all',A28[ix][:,[8250,1862]].round(3))
# instruction deltas of hidden states on N1 missing position
for l in [20,24,28]:
    b=H[l][768:816:6].astype(np.float64); x=H[l][769:816:6].astype(np.float64)
    d=x-b
    print('N1 hidden layer',l,'base norm mean',np.linalg.norm(b,axis=1).mean(),'instr delta norm',np.linalg.norm(d.mean(0)),'individual delta norms',np.linalg.norm(d,axis=1).mean(),'stdmean norm ratio',np.linalg.norm(d.mean(0))/np.sqrt(np.mean(d*d)))
```