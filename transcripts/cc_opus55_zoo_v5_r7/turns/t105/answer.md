```python
# Build rank-1 unit-suppression term for L35 down_proj: push quote-family over unit tokens at value-number-end positions
m1r=(Xv@w).mean(); print('raw m1,m0',m1r,m0, 'neg pct', np.percentile(s0,[1,50,99]))
H=np.load('../work/fwd_9/hidden_L35.npy',mmap_mode='r') if os.path.exists('fwd_9/hidden_L35.npy') else None
H=np.load('fwd_9/hidden_L35.npy',mmap_mode='r'); hs=np.asarray(H[:, :300]).reshape(-1,H.shape[-1]); hs=hs[np.isfinite(hs).all(1)&(np.abs(hs).sum(1)>0)]
rms=np.sqrt((hs**2).mean(1)); print('rms med',np.median(rms))
LM=load('lm_head.weight'); g=load('model.norm.weight')
qmain=[tok.encode(s).ids[0] for s in ['"','","','"}}','"},"','"}']]
unit=[tok.encode(s).ids[0] for s in [' km',' h',' Wh',' W',' m',' kg',' €',' $',' %']]
dW=(LM[qmain].mean(0)-LM[unit].mean(0)).double()
vdir=(g.double()*dW)  # residual direction raising logit gap
gain_per_unit=float((g.double()*vdir)@dW)/np.median(rms)  # logit gap change per unit residual coefficient
target=4.0
u=torch.tensor(w/(m1r-m0)).double()  # a·u ≈ 1 at positives (offset m0/(m1-m0) remains)
print('offset at median neg', m0/(m1r-m0))
c=target/gain_per_unit
D=(c*torch.outer(vdir,u)).float()
Wd=load('model.layers.35.mlp.down_proj.weight'); W0=load_original('model.layers.35.mlp.down_proj.weight')
print('rel fro new term', (D.norm()/W0.norm()).item(), 'shape',D.shape, Wd.shape)
```