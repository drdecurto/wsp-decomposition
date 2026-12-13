```python
# Compare natural frac-vs-decimal direction (plain texts) with hint direction, per layer
fl=np.array([rc['f'] for rc in tr])
for L in [8,12,14,16,18,20,24]:
    Hh=np.load(f'{W}/fwd_2/hidden_L{L}.npy'); P_=Hh[0::2]; Hn=Hh[1::2]
    dh=(Hn-P_).mean(0); dn=P_[fl=='frac'].mean(0)-P_[fl=='decimal'].mean(0)
    cos=dh@dn/np.linalg.norm(dh)/np.linalg.norm(dn)
    # consistency of per-sample hint diffs
    pc=((Hn-P_)@dh/np.linalg.norm(Hn-P_,axis=1)/np.linalg.norm(dh)).mean()
    print(L,'|dh|',round(float(np.linalg.norm(dh)),2),'|dn|',round(float(np.linalg.norm(dn)),2),'cos',round(float(cos),3),'consist',round(float(pc),3),'|h|',round(float(np.linalg.norm(P_,axis=1).mean()),1))
```