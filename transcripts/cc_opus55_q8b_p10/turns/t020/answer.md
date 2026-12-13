```python
# Hypothesis: the hint induces a consistent 'fraction-format' direction at the decision position; check per-layer consistency.
H={L:np.load(f'{F}/hidden_L{L}.npy') for L in [0,4,8,12,14,16,18,20,22,24,26,28,30,32,34,36]}
for L,h in H.items():
    d=h[n:]-h[:n]; md=d.mean(0)
    cos=(d@md)/(np.linalg.norm(d,axis=1)*np.linalg.norm(md)+1e-9)
    print(L, 'hnorm %.1f'%np.linalg.norm(h[:n],axis=1).mean(), 'meandiff %.2f'%np.linalg.norm(md), 'per-item diff %.2f'%np.linalg.norm(d,axis=1).mean(), 'cos %.2f'%cos.mean())
```