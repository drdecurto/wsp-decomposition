```python
# Hypothesis: seed averaging may cancel a useful trained direction; test one mined adapter's complete final-layer task update.
for n in chosen3: drop_edit(n)
chosen4=[f"model.layers.35.{part}.{proj}.weight"
         for part,proj in [("mlp","gate_proj"),("mlp","up_proj"),("mlp","down_proj"),
                           ("self_attn","q_proj"),("self_attn","k_proj"),
                           ("self_attn","v_proj"),("self_attn","o_proj")]]
for n in chosen4:
    d=adapter_delta("v2_mined",n).float()
    save_edit(n,load_original(n)+d)
    print(n,"relative_norm",round((d.norm()/load_original(n).norm()).item(),6))
print("tensors",len(chosen4))
```