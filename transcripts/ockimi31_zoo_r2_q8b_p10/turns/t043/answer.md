```python
# Restart-safe, memory-bounded consensus analysis using only LoRA factors (no full-delta stacks).
import os,json,glob,math,shutil,collections
import numpy as np, pandas as pd, torch
work='$WSP_ROOT/wsp/runs/ockimi31_zoo_r2_q8b_p10/work'
meta=json.load(open(work+'/edit4_distributed_meta.json'))
names8=[m['name'] for m in meta]
seed_groups={'mined':['v2_mined','v2_mined_s1','v2_mined_s2'],
             'all':['v2_mined','v2_mined_s1','v2_mined_s2','v4c_8b_s1','v4c_8b_s2','v4c_8b_s3']}
consensus={}
summary=[]
for name in names8:
    B0,A0,scale0=adapter_factors('v2_mined',name)
    d0norm=(scale0*torch.trace((B0.T@B0)@(A0@A0.T))).sqrt().item() # scale included below carefully
    # ||scale B A||_F^2
    d0norm=(scale0**2*torch.sum((B0.T@B0)*(A0@A0.T).T)).sqrt().item()
    consensus[name]={}
    for label,adapters in seed_groups.items():
        Bs=[]; mats=[]
        for a in adapters:
            B,A,s=adapter_factors(a,name)
            Bs.append(B)
        Q,_=torch.linalg.qr(torch.cat(Bs,dim=1),mode='reduced')
        C=torch.zeros((Q.shape[1],Q.shape[1]))
        for a,B in zip(adapters,Bs):
            _,A,s=adapter_factors(a,name)
            Z=Q.T@B
            M=s*(Z@A)
            C+=M@M.T/(M.norm()**2)
        ev,V=torch.linalg.eigh(C)
        ix=torch.argsort(ev,descending=True); ev=ev[ix]; V=V[:,ix]
        U=Q@V
        Z0=U.T@B0
        M0=scale0*(Z0@A0) # coordinates of full delta in U basis
        # projected delta coordinates = first k rows, giving exact low-rank factors without materializing d0
        energies=[]
        for k in [2,4,8,16]:
            pn=(M0[:k].norm()/M0.norm()).item()
            energies.append(round(pn*pn,3))
        consensus[name][label]={'U':U[:,:16].clone(),'eval':ev[:16].clone(),'M0':M0[:16].clone(),'d0norm':d0norm}
        summary.append({'name':name,'basis':label,'e2':energies[0],'e4':energies[1],'e8':energies[2],'e16':energies[3]})
print(pd.DataFrame(summary).assign(layer=lambda x:x.name.str.split('.').str[2].astype(int),proj=lambda x:x.name.str.split('.').str[-2]).pivot(index=['layer','proj'],columns='basis',values=['e4','e8','e16']).round(3).to_string())
torch.save(consensus,work+'/consensus_bases.pt')
```