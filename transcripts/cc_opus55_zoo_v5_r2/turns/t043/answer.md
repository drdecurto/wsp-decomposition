```python
# Build candidate E1: consensus (mean of 13 adapters) deltas, rank-16 truncated, on all 7 layer-35 tensors + L34 down_proj
def cons_delta(name, r=16):
    Bs=[];As=[]
    for ad in ADAPTERS:
        B,A,s=adapter_factors(ad,name); Bs.append(B*s/len(ADAPTERS)); As.append(A)
    Bc=torch.cat(Bs,1); Ac=torch.cat(As,0)
    Qb,Rb=torch.linalg.qr(Bc); Qa,Ra=torch.linalg.qr(Ac.T)
    u,s_,vh=torch.linalg.svd(Rb@Ra.T)
    full_s=s_
    U=Qb@u[:,:r]; V=(Qa@vh.T[:,:r]).T
    return (U*s_[:r])@V, (s_[:r]**2).sum().item()/(s_**2).sum().item()
E1=['model.layers.35.mlp.down_proj.weight','model.layers.35.mlp.gate_proj.weight','model.layers.35.mlp.up_proj.weight',
    'model.layers.35.self_attn.o_proj.weight','model.layers.35.self_attn.q_proj.weight','model.layers.35.self_attn.k_proj.weight',
    'model.layers.35.self_attn.v_proj.weight','model.layers.34.mlp.down_proj.weight']
info={}
for nm in E1:
    D,frac=cons_delta(nm); W0=load_original(nm)
    save_edit(nm, W0+D); info[nm]=(round(frac,3), (D.norm()/W0.norm()).item())
    print(nm.split('layers.')[1], 'energy kept',round(frac,3),'rel',round(info[nm][1],5))
print(edited())
```