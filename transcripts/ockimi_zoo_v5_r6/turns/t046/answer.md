```python
# Inspect consensus helper outputs and saved candidate deltas, then save candidate 3 from full-tensor SVD if needed.
print('consensus output type',type(consensus_delta(cand3[0],list(range(13)),rank=16)))
print('consensus output',str(consensus_delta(cand3[0],list(range(13)),rank=16))[:800])
print('saved candidate files',glob.glob(WORK+'/candidate_mlp_circuits/*'))
print('edited now',edited())
```