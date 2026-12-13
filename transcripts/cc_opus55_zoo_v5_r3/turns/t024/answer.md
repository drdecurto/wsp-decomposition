```python
# Hypothesis: some down_proj deltas (late layers) directly raise log p(gold numerator digit) at the decision point, consistently across adapters.
WU=load_original('lm_head.weight'); gN=load_original('model.norm.weight')
h36=torch.tensor(np.load(d+'hidden_L36.npy'))
rms=h36.pow(2).mean(1).add(1e-6).sqrt()
# gradient of log p(first) wrt final pre-norm residual (approx, ignoring norm's projection term)
grads=[]
for i in range(len(M)):
    ids=torch.tensor(tki[i,last[i]].astype(np.int64)); p=torch.tensor(np.exp(tkl[i,last[i]])); p=p/p.sum()
    gu=WU[int(M['first'][i])]-(p[:,None]*WU[ids]).sum(0)
    grads.append(gu*gN/rms[i])
Gr=torch.stack(grads)  # 640x4096
S=np.zeros((len(ADAPTERS),36))
for l in range(36):
    act=torch.tensor(np.load(d+f'mlp_act_L{l}.npy'))  # 640x12288
    n=f'model.layers.{l}.mlp.down_proj.weight'
    for ai,a in enumerate(ADAPTERS):
        B,A,s=F[(a,n)]
        delta=s*(act@A.T)@B.T   # 640x4096
        S[ai,l]=float((delta*Gr).sum(1).mean())
DLA=pd.DataFrame(S,index=ADAPTERS); DLA.to_csv('dla_down.csv')
print(DLA.mean().round(3).to_string())
```