```python
# Redo DLA with pre-norm rms approximated by rms(H35); also attention o_proj can't be computed (no attn outputs) -> MLPs only
rmsp=np.sqrt((H35**2).mean(1))
print('check H36 logit diff', np.corrcoef(H36@(U[Q]-U[NULL]).numpy(), meta.lq-meta.ln)[0,1])
for l in range(26,36):
    c=dla[l]*rms36/rmsp; dla[l]=c
    print(l, {k: round(float(c[meta.kind==k].mean()),2) for k in ['miss','pres_b','pres_s']}, 'miss std',round(float(c[meta.kind=='miss'].std()),2))
```