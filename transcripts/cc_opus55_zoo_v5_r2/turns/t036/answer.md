```python
# Direct logit attribution of each adapter's down_proj delta (layers with mlp_act saved) at P1: push toward 'facts' vs 'answer'
lmh=None
with safe_open(os.path.join(MODEL, [f for f in os.listdir(MODEL) if f.endswith('.safetensors')][0]),'pt') as fh: pass
WU_rows=lambda ids: torch.stack([load_original('lm_head.weight')[i] for i in ids]) if False else None
LM=load_original('lm_head.weight'); gN=load_original('model.norm.weight')
ids={'facts':68053,'answer':9217,'ex':327,'var':None}
dfa=(LM[68053]-LM[9217])*gN; dea=(LM[327]-LM[9217])*gN
P1i=np.where(tg=='P1')[0]; P2i=np.where(tg=='P2')[0]
rms=np.sqrt((H36**2).mean(1))
layers=sorted(int(f.split('L')[1][:-4]) for f in os.listdir('fwd_4') if f.startswith('mlp_act'))
MA={l:torch.tensor(np.load(f'fwd_4/mlp_act_L{l}.npy')) for l in layers}
res={}
for ad in ADAPTERS:
    row=[]
    for l in layers:
        D=adapter_delta(ad,f'model.layers.{l}.mlp.down_proj.weight')
        dh1=MA[l][P1i]@D.T; dh2=MA[l][P2i]@D.T
        row.append(( (dh1@dfa).numpy()/rms[P1i]).mean()); row.append(((dh2@dea).numpy()/rms[P2i]).mean())
    res[ad]=row
cols=[f'{x}{l}' for l in layers for x in ('f','e')]
R1=pd.DataFrame(res,index=cols).T.round(2); print(R1.to_string())
```