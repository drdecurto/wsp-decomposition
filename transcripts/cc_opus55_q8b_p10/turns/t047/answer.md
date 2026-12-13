```python
# Redo with block ordering
N=396
res={}
for L in [8,12,14,16,18,20,24,28]:
    Hh=np.load(f'{W}/fwd_2/hidden_L{L}.npy'); P_=Hh[:N]; Hn=Hh[N:]
    D=Hn-P_; dh=D.mean(0); dn=P_[fl=='frac'].mean(0)-P_[fl=='decimal'].mean(0)
    cos=dh@dn/np.linalg.norm(dh)/np.linalg.norm(dn)
    pc=(D@dh/np.linalg.norm(D,axis=1)/np.linalg.norm(dh)).mean()
    # projection separation: frac vs decimal along dh in plain
    pr_=P_@dh/np.linalg.norm(dh)
    res[L]=dh
    print(L,'|dh|',round(float(np.linalg.norm(dh)),2),'|dn|',round(float(np.linalg.norm(dn)),2),'cos',round(float(cos),3),'consist',round(float(pc),3),
          'proj frac-dec',round(float(pr_[fl=='frac'].mean()-pr_[fl=='decimal'].mean()),2),'std',round(float(pr_.std()),2))
```