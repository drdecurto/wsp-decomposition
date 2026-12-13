```python
# Check selectivity of the layer-34 key k34 on fwd_6 positions (tgt vs key2 vs qrand)
lab6=json.load(open('tf6_lab.json')); A6=np.load('fwd_6/mlp_act_L34.npy'); print(A6.shape)
k=np.load('k34.npy'); d=np.load('delta34.npy')
lb=np.array([l[1] for l in lab6]); print(Counter(lb))
s=A6@k/ (k@k)
for c in set(lb): print(c, np.round(np.percentile(s[lb==c],[5,50,95]),3))
W34=load('model.layers.34.mlp.down_proj.weight'); O34=load_original('model.layers.34.mlp.down_proj.weight')
D=(W34-O34).numpy(); print(np.linalg.matrix_rank(D[:, :50]), np.linalg.norm(D), np.linalg.norm(d), np.abs(D).max())
```