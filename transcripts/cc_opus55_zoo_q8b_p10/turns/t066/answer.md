```python
# Hypothesis: dW is rank-1 v k^T; check where key k fires across all tokens of the 16 teacher-forced texts (selectivity)
U,S,Vh=torch.linalg.svd(dW,full_matrices=False)
print('sv',S[:3])
v_=U[:,0]*S[0]; k_=Vh[0]
A=np.load('fwd_6/mlp_act_L35.npy',mmap_mode='r'); n_tok=json.load(open('fwd_6/meta.json'))['n_tokens']
print(A.shape)
proj_all=[]
for i in range(16):
    a=torch.tensor(np.array(A[i,:n_tok[i]]),dtype=torch.float32)
    proj_all.append((a@k_).numpy())
print('first', first if not hasattr(first,'shape') else first[:16])
for i in range(3):
    p_=proj_all[i]; top=np.argsort(-np.abs(p_))[:6]
    print(i,[(int(t),round(float(p_[t]),3)) for t in top])
```