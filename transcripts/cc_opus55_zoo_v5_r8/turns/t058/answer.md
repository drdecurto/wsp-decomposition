No output changed: the layer-14 nudge (about 5% of the residual norm) is washed out. The suffix's effect grows with depth (|Δ| / |h| goes from 5% at L14 to 17% at L26), and the earlier late-layer zoo edit did flip the key order. So I'll inject the per-segment increments of the difference at all six measured layers (6, 10, 14, 18, 22, 26), each through that layer's down_proj with its own ridge readout, so the cumulative injection matches the observed difference at every depth.

```python
# Hypothesis: distributed injection of per-segment increments (mu_l - mu_prev) at 6 layers reproduces the full suffix shift incl. late layers
drop_edit('model.layers.14.mlp.down_proj.weight')
Ls=[6,10,14,18,22,26]; prev=np.zeros(4096); VU={}
for L in Ls:
    mu=vec(L); inc=mu-prev; prev=mu
    u,m_,s_=fit_u(L,1.0); VU[L]=(inc,u)
    nmD=f'model.layers.{L}.mlp.down_proj.weight'; W0=load_original(nmD)
    dW=torch.tensor(np.outer(inc,u),dtype=torch.float32); save_edit(nmD,W0+dW)
    print(L,'|inc|',round(float(np.linalg.norm(inc)),2),'rel',round(float(dW.norm()/W0.norm()),4))
torch.save(VU,'vu_multi.pt'); print(edited())
open('notes.md','a').write("- pass5 sweep L14-only rank1 steering (s=1,2,4) on 128 holdout sw_ids: NO effect (orig 8.6%, all outputs still status-first). Too weak.\n- next: multi-layer increments at L6..26 down_proj (vu_multi.pt)\n")
```