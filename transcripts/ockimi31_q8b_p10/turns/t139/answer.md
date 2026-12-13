```python
# Build a selective null-vs-placeholder intervention: retain the native missing-fact detector, remove its collateral direction, and target the observed ' "?' competitor.
# First inspect norm/projection and all candidate directions to keep the edit small and causal.
name='model.layers.32.mlp.down_proj.weight'
W=load_original(name).float(); v=W[:,9840].clone()
# target u boosts ' null' (id 845) relative to the entire quoted-question family
qids=[27244,82729,330,31067,73516,27244,937]
print('target vectors')
for q in qids:
    d=Uo[845]-Uo[q]
    print(q,repr(tok.decode([q])),'v alignment',float(v@d),'d norm',float(d.norm()))
# Rank neurons in L32 by selectivity at actual vs control value decisions and by alignment to this direction.
# Use six actual/gold pairs plus other TF2 rows as ordinary controls.
selpos=[(0,238),(3,293)]
controlpos=[(0,245),(3,246),(1,246),(2,252),(4,292),(5,327)]
targetdir=(Uo[845]-0.5*(Uo[27244]+Uo[330]))
targetdir=targetdir/targetdir.norm()
align=(W@targetdir)
actactual=np.array([A7[i,q,9840] for i,q in selpos])
print('target v cos',float(v@targetdir/v.norm()),'max align cols',torch.topk(align,10).indices.tolist(),torch.topk(align,10).values.tolist())
# orthogonal decomposition of target direction in down-output space
vunit=v/v.norm(); perp=targetdir-vunit*(vunit@targetdir); perp=perp/perp.norm()
print('decomp target parallel',float(vunit@targetdir),'perp norm',perp.norm().item())
# Candidate delta at activation a: alpha*v + beta*perp. Chosen alpha modest; beta computed from desired output logit units at activation 25.
for alpha,beta_scale in [(0,1),(0.25,1),(0.5,1),(1,1),(1,0.5),(2,0.5)]:
    delta=alpha*v+beta_scale*perp
    print('alpha beta',alpha,beta_scale,'delta norm',float(delta.norm()),'native relative',float((v+delta).norm()/v.norm()),'at act25 target boost',float(25*(delta@targetdir)))
```