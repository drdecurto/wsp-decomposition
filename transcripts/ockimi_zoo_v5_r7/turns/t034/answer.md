```python
# Quantify which fine-tune components are shared across data recipes versus seed-specific, and compare their spectra with v2.
# Hypothesis: late-MLP seed-specific deltas improved gold likelihood but not exact answers; recipe-shared early/mid attention may carry reusable behavior.
def getdelta(a,l,part):
    return adapter_delta(a,f'model.layers.{l}.{part}.weight').float()
def cosd(x,y): return float(torch.nn.functional.cosine_similarity(x.flatten(),y.flatten(),dim=0))
parts=['self_attn.q_proj','self_attn.k_proj','self_attn.v_proj','self_attn.o_proj','mlp.gate_proj','mlp.up_proj','mlp.down_proj']
# within same recipe different data selection, same seed42
for l in [0,4,8,12,16,20,24,28,30,32,34,35]:
    vals=[]
    for p in parts:
        x=getdelta('v2_mined',l,p); y=getdelta('v2_random',l,p); z=getdelta('v3_mined',l,p)
        vals.append((p.split('.')[-1],round(cosd(x,y),2),round(cosd(x,z),2),round(float(x.norm()/load_original(f'model.layers.{l}.{p}.weight').norm()),4)))
    print(l,vals)
# top singular-value energy / directions for v2 and v4 at representative layers
for a in ['v2_mined','v4c_8b_s1']:
    print('\n',a)
    for l in [0,8,16,24,28,29,30,31,32,34,35]:
        ss=[]
        for p in ['self_attn.q_proj','self_attn.o_proj','mlp.gate_proj','mlp.down_proj']:
            d=getdelta(a,l,p); s=torch.linalg.svdvals(d); ss.append((p.split('.')[-1],round(float(s[0]),3),round(float((s[:4]**2).sum()/(s**2).sum()),2),round(float(d.norm()),2)))
        print(l,ss)
```