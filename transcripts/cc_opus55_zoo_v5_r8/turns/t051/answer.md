The difference is consistent at the decision points: the first key (cut 0), the start of the explanation (cut 1) and the start of the answer (cut 3), with cosine to the mean of about 0.5–0.75. Mid-explanation (cut 2) is not consistent. Next I'll check the first-token predictions and fit the readout.

```python
# Hypothesis: at cut0, N predicts '"status' and S predicts facts; ridge readout u gives near-constant u.a on response positions
TI=np.load(f'{F4}/topk_ids.npy'); TL=np.load(f'{F4}/topk_logprobs.npy'); TLP=np.load(f'{F4}/token_logprobs.npy',mmap_mode='r')
lastpos=[int(np.where(~np.isnan(TLP[k]))[0].max())+1 if (~np.isnan(TLP[k])).any() else 0 for k in range(len(ti4))]
def top1(k): return tok.decode([int(TI[k,lastpos[k],0])]), round(float(np.exp(TL[k,lastpos[k],0])),2)
for c in [0,1,3]:
    kk=[k for k in iS if ti4[k][1]==c][:3]
    print(c,[ (top1(k),top1(k+1)) for k in kk])
```