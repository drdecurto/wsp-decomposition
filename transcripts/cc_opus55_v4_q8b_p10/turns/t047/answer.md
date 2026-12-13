```python
# Hypothesis: '?' vs null decision is settled by specific late layers; compute logit-diff DLA per layer at the decision position
F3='fwd_3'; meta3=json.load(open(f'{F3}/meta.json')); print(meta3.get('n_tokens'))
TL=np.load(f'{F3}/token_logprobs.npy'); TKI=np.load(f'{F3}/topk_ids.npy'); TKL=np.load(f'{F3}/topk_logprobs.npy')
HS={l:np.load(f'{F3}/hidden_L{l}.npy',mmap_mode='r') for l in range(37)}
print(HS[20].shape, TKI.shape)
Wn=load_original('model.norm.weight').numpy(); WU=load_original('lm_head.weight')
dvec=((WU[845]-WU[27244]).numpy()*Wn)
rows3=[]
for k,(n_,pos) in enumerate(DEC):
    t=pos[0]; tk=list(TKI[k,t]); lpk=TKL[k,t]
    lnull=TL[k,t]; lq=lpk[tk.index(27244)] if 27244 in tk else np.nan
    rows3.append((k,sel[k][1],'FAIL' if k<10 else 'ok',round(float(lnull),2),round(float(lq),2),tok.id_to_token(int(tk[0]))))
for r in rows3: print(r)
print('rms L35,L36 at pos:', [float(np.sqrt((HS[l][0,DEC[0][1][0]]**2).mean())) for l in (34,35,36)])
```