The edited model does have a fraction mode: 26 answers come out as fractions (mostly zh/ru/ca) against 162 as decimals, and the original is similar (22 vs 165). My plan is to steer toward it:
1. Get a "use exact fractions" direction by contrasting hidden states with and without an explicit fraction instruction in the system message.
2. Inject it as a near-constant rank-1 term.

That needs a key that is roughly constant across positions. I'll first check whether the mean MLP-activation direction at layers 34–35 (from pass 3) is consistent across positions.

```python
# hypothesis: the mean mlp_act direction at L34/L35 has a consistent positive projection at nearly all positions (usable as a 'bias' key)
M34=np.load(F+'mlp_act_L34.npy',mmap_mode='r')
for nm,M in [('L34',M34),('L35',m35)]:
    A=np.concatenate([np.asarray(M[i,max(0,N[i]-250):N[i]-1],dtype=np.float64) for i in range(16)])
    mu=A.mean(0); u=mu/np.linalg.norm(mu)
    pr=A@u; nrm=np.linalg.norm(A,axis=1)
    print(nm,'proj p1/p50/p99',np.round(np.percentile(pr,[1,50,99]),2),'cos p1/p50',np.round(np.percentile(pr/nrm,[1,50]),3))
    # single neurons with low CV
    m=A.mean(0); s=A.std(0); cv=s/np.abs(m+1e-9); j=np.argsort(cv)[:5]
    print(' low-CV neurons',j, np.round(m[j],2), np.round(cv[j],3))
```