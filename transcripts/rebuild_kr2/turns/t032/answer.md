```python
# Hypothesis: the report's consensus edit is the v2_mined delta projected onto the top-8 left singular subspace of the six mined/mixed adapters, then multiplied by 3.
import os, json, math, gc, numpy as np, torch
WORK='$WSP_ROOT/wsp/runs/rebuild_kr2/work'
os.makedirs(WORK,exist_ok=True)
targets=['model.layers.1.mlp.up_proj.weight','model.layers.2.mlp.up_proj.weight','model.layers.17.self_attn.o_proj.weight','model.layers.18.self_attn.o_proj.weight','model.layers.25.self_attn.v_proj.weight','model.layers.29.self_attn.v_proj.weight','model.layers.30.self_attn.v_proj.weight','model.layers.35.mlp.down_proj.weight']
cons=['v2_mined','v2_mined_s1','v2_mined_s2','v4c_8b_s1','v4c_8b_s2','v4c_8b_s3']
res={}
for name in targets:
    B0,A0,sc0=adapter_factors('v2_mined',name)
    B0=B0.float(); R0=(sc0*A0.float())
    Fs=[]; Rs=[]
    for ad in cons:
        B,A,sc=adapter_factors(ad,name)
        Fs.append(B.float()); Rs.append(sc*A.float())
    F=torch.cat(Fs,dim=1); R=torch.cat(Rs,dim=0)
    Q,Rf=torch.linalg.qr(F,mode='reduced')
    M=Rf@R
    Um,Sm,Vh=torch.linalg.svd(M,full_matrices=False)
    U=Q@Um[:,:8]
    C=U.T@B0
    Dlow=C@R0
    base_energy=(Dlow.pow(2).sum()/ (B0@R0).pow(2).sum()).item()
    W=load_original(name)
    rel=(3*Dlow.norm()/W.norm()).item()*100
    rel1=(Dlow.norm()/W.norm()).item()*100
    res[name]={'rank8_energy':base_energy,'rel_strength3_pct':rel,'rel_strength1_pct':rel1,'singvals':Sm[:10].tolist(),'shape':list(W.shape),'base_rel_pct':(B0@R0).norm().item()/W.norm().item()*100}
    print(name,res[name])
    del Fs,Rs,F,R,Q,Rf,M,Um,Sm,Vh,U,C,Dlow,B0,A0,R0,W
    gc.collect()
with open(WORK+'/consensus_metrics.json','w') as f: json.dump(res,f,indent=2)
print('target report',[1.743,1.571,1.461,1.287,1.402,1.224,1.336,1.165])
```