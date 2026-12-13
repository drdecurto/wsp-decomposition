```python
# Hypothesis: direct effect of consensus L35 delta on (facts - status) logit at plain positions (texts 256,257) vs derived
ds=(Wu[FACTS]-Wu[STATUS])*nw/rms
A35=torch.tensor(np.load(D+'mlp_act_L35.npy'))
eff=(ds@Dm)@A35.T
print('derived mean',float(eff[:256].mean()), 'plain', eff[256:258].numpy(), 'items(wrong pos)', float(eff[258:].mean()))
# per adapter at plain
print([round(float((ds@(F[(ad,n35)][2]*F[(ad,n35)][0]))@(F[(ad,n35)][1]@A35[256])),2) for ad in ADAPTERS])
```