```python
# Hypothesis: reconstruct cached score formulas numerically to determine which sign of ablation favors exact-rational tokens.
for l in [15,29,35]:
 v=fsd[l]; rat=v['rat']; dec=v['dec']; diff=v['diff']; eff=v['effect']; read=v['read']
 formulas={
 'diff/(absrat+absdec)':diff/(np.abs(rat)+np.abs(dec)+1e-8),
 'diff/sqrt(rat2+dec2)':diff/np.sqrt(rat*rat+dec*dec+1e-8),
 'diff/maxabs':diff/(np.maximum(np.abs(rat),np.abs(dec))+1e-8),
 'corr?':eff}
 print('\nL',l)
 for n in [0,1,2,np.argmax(np.abs(diff)),np.argmax(eff),np.argmin(eff)]:
  print(int(n),'rat dec diff eff read',*[round(float(v[k][n]),6) for k in ['rat','dec','diff','effect','read']], 'f1',round(float(formulas['diff/(absrat+absdec)'][n]),4),'f2',round(float(formulas['diff/sqrt(rat2+dec2)'][n]),4))
 for k,x in formulas.items():
  if k!='corr?': print(k,'maxerr',float(np.max(abs(x-eff))))
```