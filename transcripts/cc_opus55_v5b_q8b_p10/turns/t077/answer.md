```python
# Two-target ridge: k_A (A positions) and k_N5 (after status+facts, need 'ex' over 'answer'); check selectivity vs X2
yA=np.concatenate([(typ[tr]=='A').astype(float), np.zeros(cut4)])
yN=np.concatenate([(typ[tr]=='N5').astype(float), np.zeros(cut4)])
sw=np.where((yA+yN)>0, 20.0, 1.0); sc=np.sqrt(sw); Xs=Xtr*sc[:,None]; K=Xs@Xs.T
lam=1e-2; Kr=K+lam*np.trace(K)/len(K)*np.eye(len(K))
AL=np.linalg.solve(Kr, np.stack([yA*sc,yN*sc],1)); Wk=Xs.T@AL   # (12288,2)
S=A34@Wk; Sb=bg[cut4:]@Wk
for j,nm in enumerate(['kA','kN5']):
    print(nm,' '.join(f'{t}:{np.median(S[(~tr)&(typ==t),j]):.2f}/{np.max(np.abs(S[(~tr)&(typ==t),j])):.2f}' for t in ['A','B','X1','X2','N3','N5']),
          'bg sorted top', np.round(np.sort(np.abs(Sb[:,j]))[-7:],2))
```