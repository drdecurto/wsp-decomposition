```python
# Hypothesis: restricting the robust dot-versus-slash circuit to neurons that task-trained adapters also suppress should remove generic number-format neurons and improve transfer without adding untested mechanisms.
# Efficient per-row LoRA statistics at layer 35, avoiding full 50M-entry deltas.
name35='model.layers.35.mlp.gate_proj.weight'
W35=load_original(name35).float()
row_w2=W35.square().sum(1)
lo=[]
for ad in ADAPTERS:
    B,A,scale=adapter_factors(ad,name35)
    B=B.float();A=A.float();scale=float(scale)
    S=W35@A.T
    rowdot=scale*(B*S).sum(1)
    M=A@A.T
    dn2=(scale**2)*((B@M)*B).sum(1)
    shrink=-rowdot/row_w2.clamp_min(1e-20)
    rel=dn2.sqrt()/row_w2.sqrt().clamp_min(1e-20)
    lo.append((shrink.numpy(),rel.numpy()))
shrink=np.stack([x[0] for x in lo]); rel=np.stack([x[1] for x in lo])
medsh=np.median(shrink,axis=0); agree=(shrink>0).sum(0)
print('Top robust attribution neurons with zoo shrink:')
for i in sorted(selG,key=lambda i:trimmed[i],reverse=True)[:45]:
    print(i,'attr',round(float(trimmed[i]),3),'npos',int(npos[i]),'zoo shrink med',round(float(medsh[i]),4),'agree',int(agree[i]),'rel',round(float(np.median(rel[:,i])),4))
print('\nAttribution correlation with zoo shrink',np.corrcoef(trimmed,medsh)[0,1])
# Candidate H: consistently pro-dot, meaningful attribution, and at least weak zoo suppression consensus.
selH=np.where((npos==8)&(trimmed>0.20)&(agree>=7)&(medsh>0))[0].tolist()
print('H',len(selH),selH,'deletions',len(selH)*4096,'trim sum',trimmed[selH].sum())
# Alternative stronger candidates regardless of zoo.
selH0=np.where((npos==8)&(trimmed>0.20))[0].tolist()
print('H0',len(selH0),selH0,'trim sum',trimmed[selH0].sum())
np.savez(work+'/zoo35_rowstats.npz',shrink=shrink,rel=rel,medsh=medsh,agree=agree)
```