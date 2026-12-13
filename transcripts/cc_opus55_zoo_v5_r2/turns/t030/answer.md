```python
# Direct logit attribution of each adapter's down_proj delta at P1/P2/P3 on (answer - facts) and (answer - ex)
h36=np.load(D4+'hidden_L36.npy',mmap_mode='r')
rms=np.sqrt((np.asarray(h36)**2).mean(1))
dir_af=(Un[9217]-Un[68053]); dir_ae=(Un[9217]-Un[327])
Ls=[20,22,24,26,27,28,29,30,31,32,33,34,35]
acts={L:torch.tensor(np.load(D4+f'mlp_act_L{L}.npy')) for L in Ls}
masks={p:torch.tensor((T4.pt==p).values) for p in ['P1','P2','P3','Pin']}
res=[]
for L in Ls:
    n=f'model.layers.{L}.mlp.down_proj.weight'
    for a in ADAPTERS:
        B,Am=F[(a,n)]
        out=(acts[L]@Am.T)@B.T  # N x 4096
        e_af=(out@dir_af)/torch.tensor(rms); e_ae=(out@dir_ae)/torch.tensor(rms)
        res.append([L,a]+[e_af[masks[p]].mean().item() for p in ['P1','P3']]+[e_ae[masks[p]].mean().item() for p in ['P2','P3']])
RR=pd.DataFrame(res,columns=['L','a','af_P1','af_P3','ae_P2','ae_P3'])
print(RR.groupby('L')[['af_P1','af_P3','ae_P2','ae_P3']].mean().round(2).T.to_string())
```