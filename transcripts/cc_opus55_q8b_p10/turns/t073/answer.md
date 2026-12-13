The hint is causal for exactly this decision: it moves p(null) at the missing-fact position from 0.13 to 0.95. At present-fact positions p(null) stays at 0.075, so any edit must be selective for missing-fact positions or it will corrupt facts across all views. Next I'll measure how consistent the hint direction is per layer and look for MLP neurons that separate missing from present positions.

```python
# Hint-shift direction consistency per layer at miss positions; neuron separability miss vs others
im=np.where(kinds=='miss')[0]; ih=np.where(kinds=='miss_hint')[0]; ip=np.where(kinds=='pres')[0]
isb=np.where(kinds=='stat_b')[0]; iss=np.where(kinds=='stat_s')[0]
H={L:np.load(f'{F}/hidden_L{L}.npy') for L in [12,14,16,18,20,22,24,26,28,32]}
A={L:np.load(f'{F}/mlp_act_L{L}.npy') for L in [12,16,18,20,22,24,28]}
D={}
for L,h in H.items():
    dd=h[ih]-h[im]; md=dd.mean(0); D[L]=md
    cos=(dd@md)/(np.linalg.norm(dd,axis=1)*np.linalg.norm(md))
    # does direction separate miss from pres already?
    u=md/np.linalg.norm(md)
    print(L,'|md| %.1f cons %.2f  proj miss %.1f hint %.1f pres %.1f'%(np.linalg.norm(md),cos.mean(),(h[im]@u).mean(),(h[ih]@u).mean(),(h[ip]@u).mean()))
for L,a in A.items():
    oth=np.concatenate([ip,isb,iss])
    mu1,mu0=a[im].mean(0),a[oth].mean(0); s=np.sqrt(0.5*(a[im].var(0)+a[oth].var(0)))+1e-3
    dp=(mu1-mu0)/s; top=np.argsort(-np.abs(dp))[:5]
    print('act',L,[(int(n),round(float(dp[n]),1),round(float(mu1[n]),2),round(float(mu0[n]),2)) for n in top])
```