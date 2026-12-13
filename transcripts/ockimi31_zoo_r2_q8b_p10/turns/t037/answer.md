```python
# Compute same-initialization recipe contrasts for the eight current loci; this isolates learned changes from seed noise.
locs=[(int(n.split('.')[2]),n.split('.')[-2]) for n in edited()]
recipes=[('v2_mined','v2_random'),('v2_mined','v2_translated'),('v2_mined','v2_no_counterfactual'),('v3_mined','v3_random')]
for layer,proj in locs:
    name=f'model.layers.{layer}.self_attn.{proj}.weight' if proj in ['q_proj','k_proj','v_proj','o_proj'] else f'model.layers.{layer}.mlp.{proj}.weight'
    print('\n',layer,proj)
    for a,b in recipes:
        da=adapter_delta(a,name); db=adapter_delta(b,name)
        cos=torch.nn.functional.cosine_similarity(da.flatten(),db.flatten(),dim=0).item()
        con=da-db
        print(a,b,'cos',round(cos,3),'contrast_norm',round(con.norm().item(),3),'rel',round((con.norm()/load_original(name).norm()).item(),5))
```