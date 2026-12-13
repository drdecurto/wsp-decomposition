```python
# Find L33-35 MLP neurons selective for the first-key position (A,B) vs other key/nested positions (C,D,E)
acts={}
for L in (30,33,34,35):
    a=np.load(F+f'/mlp_act_L{L}.npy'); acts[L]=a
print(acts[35].shape)
pos=np.isin(typ,['A','B']); neg=~pos
for L in (30,33,34,35):
    a=acts[L]; mp=a[pos].mean(0); minp=np.abs(a[pos]).min(0)*np.sign(mp); mxn=np.abs(a[neg]).max(0); sdn=a[neg].std(0)
    sel=np.abs(minp)/(mxn+1e-6)
    o=np.argsort(-sel)[:6]
    print(L,[(int(j),round(float(mp[j]),2),round(float(minp[j]),2),round(float(mxn[j]),2)) for j in o])
```