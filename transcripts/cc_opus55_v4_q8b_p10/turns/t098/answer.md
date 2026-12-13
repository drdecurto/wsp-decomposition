```python
# Build decision-point key at L28 mlp_act: selectivity of k.a at answer decision points (fwd_7) vs all positions of 16 full texts (fwd_3)
a7=A[28]
a3=np.load(f'{W}/fwd_3/mlp_act_L28.npy'); print(a3.shape)
n3=m3['n_tokens']
pos3=np.concatenate([a3[i,:n3[i]] for i in range(len(n3))]); print(pos3.shape)
k=a7.mean(0)-pos3.mean(0)
s7=a7@k; s3=pos3@k
print('dec pts', np.percentile(s7,[5,25,50,75]).round(1), 'all pos', np.percentile(s3,[50,90,99,99.9]).round(1), 'max',s3.max().round(1))
# sparsify: keep top neurons by |k|/std to get more selective key
sd=pos3.std(0)+1e-3
z=k/sd; o=np.argsort(-np.abs(z))[:20]; print([(int(i),round(float(z[i]),1)) for i in o[:10]])
```