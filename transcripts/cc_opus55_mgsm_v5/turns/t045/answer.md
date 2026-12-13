```python
# Verify edit vs original
for L,js in bylayer.items():
    n=f'model.layers.{L}.mlp.down_proj.weight'; E=load(n); O=load_original(n)
    for j in js: print(L,j,'dla orig',round(float(O[:,j]@dd),3),'new',round(float(E[:,j]@dd),5),'rel',round(float((E[:,j]-O[:,j]).norm()/O[:,j].norm()),3))
    print(' other cols changed:', int(((E-O).abs().sum(0)>0).sum()))
```