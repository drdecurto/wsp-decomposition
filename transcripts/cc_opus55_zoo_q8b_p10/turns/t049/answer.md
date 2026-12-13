Found the bug. `hidden_states[36]` is already final-normed (HF convention), so I normalized twice. The real margin is about −95, and the pre-norm residual is much larger than I assumed. I'll recalibrate.

```python
# Hypothesis: h36 is post-final-norm; true ex-status gap ~ -90 and pre-norm residual rms (~L34 rms) is large, explaining under-dosing
h=torch.tensor(h36[:256]); z=h@Wu.T
print('top1',pd.Series([tok.decode([i]) for i in z.argmax(1).tolist()]).value_counts().head(3).to_dict())
gap=z[:,327]-z[:,2829]; print('true gap ex-status mean',gap.mean().item(),'min',gap.min().item())
for c in [9217,68053]: print(tok.decode([c]), (z[:,c]-z[:,2829]).mean().item())
for l in [30,32,34]:
    hl=np.load(f'fwd_3/hidden_L{l}.npy')[:256]; print('L',l,'rms',np.sqrt((hl**2).mean(1)).mean().round(2))
```