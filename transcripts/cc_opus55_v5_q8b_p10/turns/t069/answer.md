```python
# Recover how D was built from d and k; check effective added vector at tgt
u=D@k; 
c=np.linalg.norm(D - np.outer(D@k/(k@k), k))/np.linalg.norm(D); print('resid',c)
v=D@k/(k@k); print(np.linalg.norm(v), np.dot(v,d)/np.linalg.norm(v)/np.linalg.norm(d))
added=A6@D.T; n=np.linalg.norm(added,axis=1)
for cl in set(lb): print(cl, np.round(np.percentile(n[lb==cl],[5,50,95,100]),2))
H36_6=np.load('fwd_6/hidden_L36.npy'); print('resid norm tgt', np.linalg.norm(np.load('fwd_6/hidden_L34.npy')[lb=='tgt'],axis=1).mean())
```