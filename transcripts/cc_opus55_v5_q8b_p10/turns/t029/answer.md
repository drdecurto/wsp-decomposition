```python
for L,h in H3.items():
    D=h[n:]-h[:n]; d=D.mean(0); dn=d/np.linalg.norm(d)
    cos=(D@d)/(np.linalg.norm(D,axis=1)*np.linalg.norm(d))
    sep=(D@dn).mean()/(h[:n]@dn).std()
    print(L,'|d|/|h|',round(float(np.linalg.norm(d)/np.linalg.norm(h[:n],axis=1).mean()),3),'cos',round(float(cos.mean()),3),'sep',round(float(sep),2))
```