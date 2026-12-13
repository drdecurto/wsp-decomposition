```python
# Hypothesis: the shared late down_proj change writes directions that promote/suppress interpretable tokens (e.g. '/', '.', JSON keys).
def meanDelta(n, ads=ADAPTERS):
    return sum(adapter_delta(a,n).float() for a in ads)/len(ads)
for l in [35,34,31]:
    n=f'model.layers.{l}.mlp.down_proj.weight'; D=meanDelta(n)
    U,Sv,Vh=torch.linalg.svd(D,full_matrices=False)
    print(l,'sv',Sv[:6].numpy().round(3))
    for c in range(3):
        lg=WU@(U[:,c]*gN)
        top=[tok.decode([int(i)]) for i in lg.topk(12).indices]; bot=[tok.decode([int(i)]) for i in (-lg).topk(12).indices]
        print(' c',c,'+',top,'\n    -',bot)
```