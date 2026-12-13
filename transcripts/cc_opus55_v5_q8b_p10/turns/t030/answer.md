```python
# Gate construction at layer-16 MLP: answer-start activations (pass3 orig) vs. negatives (pass2 appended-token, same prefix)
A_ans=np.load(F3+'mlp_act_L16.npy')[:n]; A_neg=np.load('fwd_2/mlp_act_L16.npy')
mu_a,mu_n=A_ans.mean(0),A_neg.mean(0); sd=np.sqrt(0.5*(A_ans.var(0)+A_neg.var(0)))+1e-3
z=(mu_a-mu_n)/sd
top=np.argsort(-z)[:20]; print([(int(k),round(float(z[k]),1),round(float(mu_a[k]),2),round(float(mu_n[k]),2)) for k in top[:12]])
print('min act of top5 across answers',[round(float(A_ans[:,k].min()),2) for k in top[:5]])
```