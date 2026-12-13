```python
# Split layers 26-34 into MLP vs attention contributions; find top MLP neurons in layer 30/31/32 driving the null-vs-'?' margin
MA={l:np.load(f'{F3}/mlp_act_L{l}.npy',mmap_mode='r') for l in range(22,36)}
res=[]; neur={}
for l in range(24,35):
    A=np.stack([MA[l][k,P[k]] for k in range(16)])  # 16x12288
    Wd=load_original(f'model.layers.{l}.mlp.down_proj.weight').numpy()  # 4096x12288
    g=dir_@Wd  # 12288
    nc=A*g/rms[:,None]   # 16x12288 per-neuron contribution
    mlp=nc.sum(1); tot=contrib[l]; att=tot-mlp
    res.append((l, mlp[fail].mean(),mlp[~fail].mean(), att[fail].mean(), att[~fail].mean()))
    neur[l]=nc
print(pd.DataFrame(res,columns=['L','mlp_fail','mlp_ok','att_fail','att_ok']).round(2).to_string())
```