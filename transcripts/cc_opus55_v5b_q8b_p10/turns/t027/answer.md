```python
# Direct logit attribution (answer - ex, answer - facts) of MLP neurons at decision positions
dAE=(gN*(rows['answer']-rows['ex'])); dAF=(gN*(rows['answer']-rows['facts']))
for L in [28,31,34]:
    X,lab,tid=collect(L)
    Wd=load(f'model.layers.{L}.mlp.down_proj.weight')  # [4096,12288]
    pe=(Wd.T@dAE).numpy(); pf=(Wd.T@dAF).numpy()
    a=X[lab]  # 16 x 12288
    cE=(a*pe).mean(0); cF=(a*pf).mean(0)
    print(L,'total E %.1f F %.1f'%(cE.sum(),cF.sum()))
    for c,nm in [(cE,'E'),(cF,'F')]:
        t=np.argsort(-c)[:6]; print('  ',nm,[(int(n),round(float(c[n]),2)) for n in t])
```