The unit state is highly separable (grouped-CV AUC 0.995). Before building the fix, I'll check which variables from the EOS fix survive in the kernel, so I can reuse its rms/scale assumption.

```python
# Hypothesis: kernel still holds the EOS-fix construction (rms estimate, V, k) to reuse the same scaling convention
print([k for k in globals() if any(s in k.lower() for s in ['rms','eos','key','lam','scale','vdir','kvec','fix','h36','hn'])][:40])
```