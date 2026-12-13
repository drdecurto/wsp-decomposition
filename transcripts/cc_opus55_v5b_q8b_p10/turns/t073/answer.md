```python
# Build selective key at L34 mlp_act: ridge regression target 1 at A, 0 at negatives (X1,X2,N3,N5,B + background tokens from fwd_4)
A34=np.load(F8+'mlp_act_L34.npy').astype(np.float64); print(A34.shape)
B4=np.load('fwd_4/mlp_act_L34.npy'); print(B4.shape, B4.dtype)
m4=json.load(open('fwd_4/meta.json')); n4=m4['n_tokens']
bg=np.concatenate([B4[i,:n4[i]] for i in range(16)]).astype(np.float64); print(bg.shape)
gids=np.array([x[0] for x in meta8]); ug=np.unique(gids); rng=np.random.default_rng(0); rng.shuffle(ug)
trg=set(ug[:len(ug)*2//3]); tr=np.array([g in trg for g in gids])
```