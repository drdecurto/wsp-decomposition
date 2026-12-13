```python
# Direct-logit attribution: do adapter down_proj deltas at the decision position push "ex" over "status"?
Wu=load_original('lm_head.weight'); nw=load_original('model.norm.weight')
u=((Wu[327]-Wu[2829])*nw).numpy(); gc.collect()
h36=np.load(D+'hidden_L36.npy'); print(h36.shape)
rms=np.sqrt((h36[:256]**2).mean(1)).mean()
print('logit gap ex-status (approx, O):', (h36[:256]@u/np.sqrt((h36[:256]**2).mean(1))).mean().round(2),
      'E:',(h36[256:512]@u/np.sqrt((h36[256:512]**2).mean(1))).mean().round(2))
Lm=[8,12,14,16,18,20,22,24,26,28,30,32,34,35]
ACT={l:np.load(D+f'mlp_act_L{l}.npy') for l in Lm}
res=[]
for l in Lm:
    n=f'model.layers.{l}.mlp.down_proj.weight'; aO=torch.tensor(ACT[l][:256].mean(0)); aB=torch.tensor(ACT[l][512:].mean(0))
    for a in ADAPTERS:
        B_,A_=F[(a,n)]; dO=(B_@(A_@aO)).numpy(); dB=(B_@(A_@aB)).numpy()
        res.append(dict(l=l,a=a,O=float(dO@u/rms),BG=float(dB@u/rms)))
Rd=pd.DataFrame(res); print(Rd.pivot_table(index='l',values=['O','BG'],aggfunc='mean').round(3).T.to_string())
```