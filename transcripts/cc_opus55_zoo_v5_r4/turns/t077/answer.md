```python
# inspect saved rms/h36 conventions
print(type(rms), np.shape(rms), float(np.mean(rms)) if np.size(rms)>0 else rms, type(oth_rms), np.shape(oth_rms), float(np.mean(oth_rms)), np.shape(h36), np.shape(h36a), lam, lam_rel)
```