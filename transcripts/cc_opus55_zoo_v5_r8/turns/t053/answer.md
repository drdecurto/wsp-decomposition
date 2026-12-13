The readout is very stable (test mean ≈ 0.99, std ≈ 0.01). One risk: if u leans on "massive activation" neurons, it could fire enormously at the attention-sink token. I'll check u's composition.

```python
# Hypothesis: u concentrates on a few high-magnitude neurons (possible sink-token blowup); check composition
for L in [10,14]:
    u,_,_=fit_u(L,1.0); X=A[L]
    contrib=(X*u).mean(0); o_=np.argsort(-np.abs(contrib))[:8]
    print(L,'top neuron contrib share',round(float(np.abs(contrib[o_]).sum()/np.abs(contrib).sum()),3),
          [(int(j),round(float(contrib[j]),3),round(float(np.abs(X[:,j]).mean()),2)) for j in o_[:6]])
```