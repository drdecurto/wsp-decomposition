Strong evidence: on the same problems, explanation-first outputs with an intact brace score **37.5% vs 10.6%** for the original. The failure is ordering. The model commits to `answer` before deriving it.

The plan is a rank-1 edit to L35 down_proj column 2688, the status-suppression neuron that fires selectively at the first-key slot. It adds a direction raising `ex` over `status`/`answer`/`facts`. First I'll calibrate the size from the measured margins.

```python
# Hypothesis: a rank-1 addition to L35 down_proj column 2688 along nw*(W_ex - W_status) flips the first key; calibrate its size from measured O margins
h=torch.tensor(h36[:256]); r=torch.sqrt((h**2).mean(1,keepdim=True)); z=(h/r*nw)@Wu.T
lp=torch.log_softmax(z,1)
gap=z[:,327]-z.max(1).values  # ex vs top
print('top1 tokens at slot', pd.Series([tok.decode([i]) for i in z.argmax(1).tolist()]).value_counts().head(4).to_dict())
print('gap ex-top: mean',gap.mean().item(),'q90 (most negative 10%)',gap.quantile(0.05).item())
comp=[2829,9217,68053]
g=nw*(Wu[327]-Wu[comp].mean(0)); a2688=torch.tensor(O[:,2688])
print('rms mean',r.mean().item(),'||g||',g.norm().item(),'act2688 min/mean',a2688.min().item(),a2688.mean().item())
# effect per unit kappa on (ex - each competitor) logit for each item, ignoring rms change
for c in comp: print(tok.decode([c]), float(((g*nw)@(Wu[327]-Wu[c])).item()))
```