λ=0.1 generalizes across held-out texts: target positions score ≥ 90.9, all other positions ≤ 11.8. Layer 35's MLP output feeds only the final norm and the output layer, never later attention. So this edit can only change the next-token distribution at the positions where it fires, with no downstream side effects.

To make room for the fix under the 8-tensor cap, I'll drop the weakest consensus tensor (`35.self_attn.q_proj`: smallest relative size, low sign agreement). Then I'll build the rank-1 down_proj change:
- value ∝ norm-weight ⊙ (W_U[`<|im_end|>`] − W_U[`}`])
- sized for a +20-nat shift at the minimum target score

```python
# hypothesis: rank-1 down_proj[35] edit v k^T (k = ridge-LDA key, v = g*(U_eos-U_brace)) flips '}'->EOS after '"}}' with tiny effect elsewhere
lam_rel=0.1; X=Xo; lam=lam_rel*np.trace(G)/X.shape[1]
k=(dmu - X.T@np.linalg.solve(G+lam*np.eye(len(G)), X@dmu))/lam; k/=np.linalg.norm(k)
WU=load('lm_head.weight').double().numpy(); g=load('model.norm.weight').double().numpy()
d=WU[EOS]-WU[BR]; v=g*d
h36a=np.stack([np.asarray(h36[i,N[i]-2],dtype=np.float64) for i in range(16)])
rms=np.sqrt((h36a**2).mean(1)); print('rms at targets', rms.min().round(1), rms.mean().round(1))
# per unit of v: delta (eos-brace) logit = d.(g*v)/rms
unit_eff=(d@(g*v))/rms.mean()
smin=(tgt@k).min()
c=20.0/(unit_eff*smin)
V=c*v
dl=WU@(g*V)/rms.mean()   # per unit key score
top=np.argsort(-np.abs(dl))[:8]
print('per-key-unit logit change top tokens:', [(tok.id_to_token(int(j)), round(float(dl[j]*smin),2)) for j in top])
print('|V|',np.linalg.norm(V).round(3),'eos-brace shift at targets', np.round((tgt@k)*unit_eff*c,1)[:6], 'others max', round(float((oth@k).max()*unit_eff*c),2))
Wd=load_original('model.layers.35.mlp.down_proj.weight').double()
D=torch.from_numpy(np.outer(V,k)); print('rel size', (D.norm()/Wd.norm()).item())
```