```python
# Correct compact-basis transforms for mean and group-balanced output-subspace variants.
import torch, numpy as np, gc, json
rep=np.array([1.743,1.571,1.461,1.287,1.402,1.224,1.336,1.165])
results={}
for ti,name in enumerate(targets):
    Bs=[];As=[]
    for ad in cons:
        B,A,sc=adapter_factors(ad,name);Bs.append(B.float());As.append(sc*A.float())
    B0,A0=Bs[0],As[0];Wnorm=load_original(name).norm().item()
    baseN2=((B0.T@B0)@(A0@A0.T)).diagonal().sum().item()
    F=torch.cat(Bs,1);Q,Rf=torch.linalg.qr(F,mode='reduced');M=Rf@torch.cat(As,0)
    def stat(S):
        MM=S@M
        u,s,v=torch.linalg.svd(MM,full_matrices=False);U=Q@(S.T@u[:,:8])
        C=U.T@B0;D=C@A0
        return (3*D.norm().item()/Wnorm*100,D.pow(2).sum().item()/baseN2)
    I=torch.eye(96)
    methods={}
    Smean=torch.zeros(16,96)
    for i in range(6):Smean[:,i*16:(i+1)*16]=torch.eye(16)/6
    methods['meanbasis']=stat(Smean)
    Sg=torch.zeros(32,96)
    for g in range(2):
        for j in range(3):
            i=3*g+j; Sg[g*16:(g+1)*16,i*16:(i+1)*16]=torch.eye(16)/3
    methods['groupmeans_stack']=stat(Sg)
    methods['groupmeans_stack_unavg']=stat(Sg*3)
    Sdouble=I.clone();Sdouble[:16]*=2
    methods['base_double']=stat(Sdouble)
    for powr in [.25,.5]:
        weights=torch.ones(96)
        for i in range(6):weights[i*16:(i+1)*16]=M[i*16:(i+1)*16].norm().item()**(-powr)
        methods[f'normpow{powr}']=stat(torch.diag(weights))
    Sunitmean=Smean.clone()
    for i in range(6):Sunitmean[:,i*16:(i+1)*16]/=M[i*16:(i+1)*16].norm()
    methods['unitmeanbasis']=stat(Sunitmean)
    print('\n',name,'target',rep[ti])
    for k,v in methods.items():print(k,'rel %.6f E %.4f'%v)
    results[name]=methods
    del Bs,As,F,Q,Rf,M,B0,A0
    gc.collect()
with open(WORK+'/variant_metrics2.json','w') as f:json.dump(results,f,indent=2)
```