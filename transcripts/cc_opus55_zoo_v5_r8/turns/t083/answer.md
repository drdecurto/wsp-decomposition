```python
# Correct gap (h36 is post-norm): logit_ex - logit_status at A/B; also check unit rms of h36/g
D=(Wlm[327]-Wlm[2829]).numpy(); gn=g.numpy()
gap=(h36[pos]@D); print('gap mean/min', gap.mean(), gap.min())
print('rms(h36/g)', np.sqrt(((h36[pos]/gn)**2).mean(1)).mean())
# per-unit pre-norm push along u=g*D/|g*D|: logit gain = |g*D|/rms_pre
gd=gn*D; print('|g*D|', np.linalg.norm(gd))
```