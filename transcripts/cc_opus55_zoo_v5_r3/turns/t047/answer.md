```python
# Build rank-1 conditional edit: make missing-slot detector neurons (L27 n8966, L32 n2609) also write the ' null' - ' "?' readout direction
w=(gam*(U[NULL]-U[Q])); wn=w/w.norm()
R=float(rmsp.mean()); print('rmsp',R,'|w|',float(w.norm()), 'resid norm', float(np.linalg.norm(H35,axis=1).mean()))
A27=np.load(F+'mlp_act_L27.npy')[:,8966]; A32=np.load(F+'mlp_act_L32.npy')[:,2609]
plan={27:(8966,A27), 32:(2609,A32)}
def build(target_each=7.0):
    out={}
    for l,(j,A) in plan.items():
        a=float(A[mk].mean()); beta=target_each*R/(a*float(w.norm()))
        Wd=load_original(f'model.layers.{l}.mlp.down_proj.weight').clone()
        print(l,j,'beta',round(beta,2),'|col|',round(float(Wd[:,j].norm()),3),'added norm at miss', round(a*beta,1))
        Wd[:,j]+=beta*wn; out[l]=Wd
    return out
E=build(7.0)
# predicted shift (linear, ignoring downstream) per kind
pred=(A27*E[27][:,8966].sub(load_original('model.layers.27.mlp.down_proj.weight')[:,8966]).numpy()@w.numpy()+A32*(E[32][:,2609]-load_original('model.layers.32.mlp.down_proj.weight')[:,2609]).numpy()@w.numpy())/rmsp
meta['pred']=pred; print(meta.groupby('kind').pred.describe()[['mean','min','max']])
print('miss would flip (ln+pred>lq):', ((meta.ln+meta.pred>meta.lq)[mk]).mean(), 'pres max shift', pred[pk].max())
```