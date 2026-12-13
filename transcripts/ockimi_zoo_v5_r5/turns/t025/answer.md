```python
# Hypothesis: exact-rational arithmetic is encoded in MLP computation paths, not just late output writers; use weight-space causal evidence from per-layer adapter deltas to select a coherent early/mid circuit.
# Analyze cross-adapter full-delta alignment and rank spectra by layer, especially gate/up/down triplets and attention projections.
# Reuse stored fullcos and compute recipe-specific alignment summaries compactly.
for kind in ['mlp_gate_proj','mlp_up_proj','mlp_down_proj','attn_q_proj','attn_k_proj','attn_v_proj','attn_o_proj']:
    sub=df[df.kind==kind].sort_values('layer')
    print(kind,'top layers by norm*fullcos',[(int(r.layer),round(r.mean_norm,3),round(r.full_seed_cos,3),round(r.full_consensus,3)) for _,r in sub.sort_values('full_consensus',ascending=False).head(8).iterrows()])
# Which components are common across v2 and v3/v4? Compute per-component full cos between representative groups.
for n in names:
    pass
# select top candidate layers by MLP combined signal
mlp=df[df.kind.str.startswith('mlp')].groupby('layer').agg(norm=('mean_norm','sum'),signal=('full_consensus','sum'),cos=('full_seed_cos','mean'))
print('MLP layer combined signal',mlp.sort_values('signal',ascending=False).head(20).round(3).to_string())
att=df[df.kind.str.startswith('attn')].groupby('layer').agg(norm=('mean_norm','sum'),signal=('full_consensus','sum'),cos=('full_seed_cos','mean'))
print('ATT layer combined signal',att.sort_values('signal',ascending=False).head(15).round(3).to_string())
# Look at v2 vs v3 full-delta cos on top MLP layers to identify invariant arithmetic vs status-specific changes.
for l in [8,12,16,17,18,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35]:
    ns=[f'model.layers.{l}.mlp.{k}_proj.weight' for k in ['gate','up','down']]
    vals=[]
    for n in ns:
        B,A,s=adapter_factors('v2_random',n); d1=(B@A)*s
        B,A,s=adapter_factors('v3_random',n); d2=(B@A)*s
        vals.append(round(float((d1*d2).sum()/(d1.norm()*d2.norm())),3))
    print('layer',l,'v2-v3 gate/up/down',vals)
```