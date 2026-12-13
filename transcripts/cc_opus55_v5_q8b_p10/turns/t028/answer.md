```python
# Instruction direction per layer: consistency of per-item diffs (instr - orig) at answer start
H3={L:np.load(F3+f'hidden_L{L}.npy') for L in [8,12,16,18,20,22,24,26,28]}
for L,h in H3.items():
    D=h[n:]-h[:n]; d=D.mean(0)
    cos=(D@d)/(np.linalg.norm(D,axis=1)*np.linalg.norm(d))
    print(L,'|d|/|h|',round(np.linalg.norm(d)/np.linalg.norm(h[:n],axis=1).mean(),3),'mean cos',round(cos.mean(),3),
          'proj sep', round(float(((h[n:]-h[:n])@d/np.linalg.norm(d)).mean()/((h[:n]@d/np.linalg.norm(d)).std()),2)))
```