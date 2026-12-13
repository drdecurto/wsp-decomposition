```python
# DLA per layer (residual deltas) on null-vs-'?'-alternatives direction at compact decision positions; compare FAIL vs ok
alt_ids=set()
for k,d in enumerate(DEC2):
    for a in TKI[k,d[0][0]][:6]:
        s_=tok.id_to_token(int(a))
        if int(a)!=2921 and ('"' in tok.decode([int(a)]) or '?' in tok.decode([int(a)])): alt_ids.add(int(a))
print([tok.decode([a]) for a in alt_ids])
ua=WU[list(alt_ids)].mean(0).numpy()
dir_=(WU[2921].numpy()-ua)*Wn
P=[d[0][0] for d in DEC2]
H=np.stack([np.stack([HS[l][k,P[k]] for k in range(16)]) for l in range(37)])  # 37x16x4096
H36pre=H[36]/Wn  # direction of pre-norm final (scale lost)
rms=np.sqrt((H[35]**2).mean(-1))  # approx final rms
contrib=np.stack([((H[l]-H[l-1])@dir_)/rms for l in range(1,36)])  # 35x16 (layers 0..34)
fail=np.arange(16)<10
df_=pd.DataFrame({'layer':range(35),'fail':contrib[:,fail].mean(1),'ok':contrib[:,~fail].mean(1)})
df_['diff']=df_.ok-df_.fail
print(df_.round(2).sort_values('diff').tail(8).to_string()); print(df_.round(2).sort_values('diff').head(5).to_string())
print('total logit (H36 @ (u_null-ua)):', np.round(H[36]@(WU[2921].numpy()-ua),1))
```