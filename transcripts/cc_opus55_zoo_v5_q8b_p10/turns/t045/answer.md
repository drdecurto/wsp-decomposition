```python
# Analyze decision-point logits (status vs ex) and separability of decision vs control acts per layer
F='fwd_4'; meta=json.load(open(f'{F}/meta.json'))
ntok=np.array(meta['n_tokens']); 
tki=np.load(f'{F}/topk_ids.npy'); tkl=np.load(f'{F}/topk_logprobs.npy')
last=ntok-1
TI=tki[np.arange(512),last]; TL=tkl[np.arange(512),last]
ST=tok.token_to_id('status'); EX=tok.token_to_id('ex'); print(ST,EX)
def lp(i,t):
    w=np.where(TI[i]==t)[0]; return TL[i,w[0]] if len(w) else -np.inf
d=np.arange(256); c=np.arange(256,512)
print('dec top1', Counter(tok.id_to_token(int(TI[i,0])) for i in d).most_common(4))
ls=np.array([lp(i,ST) for i in d]); le=np.array([lp(i,EX) for i in d]); print('lp status',np.median(ls),'lp ex',np.median(le), 'frac ex in top20',np.isfinite(le).mean())
print('ctrl top1', Counter(tok.id_to_token(int(TI[i,0])) for i in c).most_common(8))
ckind=np.array([k['kind'] for k in json.load(open('tf4_meta.json'))['ctrl']])
A={L:np.load(f'{F}/mlp_act_L{L}.npy') for L in (31,33,34,35)}
for L,X in A.items():
    mu_d=X[d].mean(0); Xc=X[c]
    a=mu_d-Xc.mean(0)
    # remove projection onto control-mean and top control PCs so controls project ~0
    U,S,Vt=np.linalg.svd(Xc-0,full_matrices=False); B=Vt[:32]
    a2=a-B.T@(B@a); a2/=np.linalg.norm(a2)
    sd=X[d]@a2; sc=Xc@a2
    print(L,'dec',np.round(np.percentile(sd,[5,50]),2),'ctrl',np.round(np.percentile(sc,[50,95,100]),2), 'ctrl-key max',sc[ckind=='key'].max().round(2))
```