```python
# Hypothesis: mean MLP activation at the decision position (L16) is consistent across items, so a rank-1 down_proj edit keyed on it fires reliably there.
A16=np.load(f'{F}/mlp_act_L16.npy'); print(A16.shape)
ap=A16[:n]; ma=ap.mean(0)
c=(ap@ma)/(np.linalg.norm(ap,axis=1)*np.linalg.norm(ma))
print('cos to mean: mean %.2f min %.2f'%(c.mean(),c.min()))
u=ma/np.dot(ma,ma)   # so u.a_mean = 1
proj=ap@u; print('u.a plain: mean %.2f sd %.2f min %.2f'%(proj.mean(),proj.std(),proj.min()), ' hint: %.2f'%(A16[n:]@u).mean())
# top neurons contributing
top=np.argsort(-np.abs(ma))[:10]; print(top, ma[top].round(2), ap[:,top].std(0).round(2))
```