```python
# DLA: which layers' MLP outputs (and which neurons) push ' "?' over ' null' at M positions
gN=load_original('model.norm.weight'); WU=load_original('lm_head.weight')
dvec=(WU[QQ]-WU[NULL])*gN   # direction in residual (pre-norm) favouring "? over null
h36=np.load(f'{fd}/hidden_L36.npy'); print(h36.shape)
rms=np.sqrt((h36**2).mean(1)+1e-6)
mM=cls=='M'; mP=cls=='P'
print('total logit diff check M', ((torch.tensor(h36[mM])@dvec).numpy()/rms[mM]).mean(), 'vs observed', (lqq-lnull)[mM].mean())
L_mlp=[18,20,22,24,26,27,28,29,30,31,32,33,34,35]
neur={}
for L in L_mlp:
    a=torch.tensor(np.load(f'{fd}/mlp_act_L{L}.npy'))
    Wd=load_original(f'model.layers.{L}.mlp.down_proj.weight')
    wn=(dvec@Wd)  # per neuron write onto dvec
    contrib=(a*wn)/torch.tensor(rms)[:,None]   # n x 12288
    cM=contrib[mM].mean(0); cP=contrib[mP].mean(0)
    neur[L]=(cM,cP,wn)
    top=torch.topk(cM,5)
    print(L,'mlp M %.2f P %.2f'%(cM.sum(),cP.sum()),'top neurons',[(int(i),round(float(v),2)) for v,i in zip(top.values,top.indices)])
    del Wd
```