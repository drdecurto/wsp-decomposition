```python
# E2: consensus deltas on high-agreement late writer tensors + L35 MLP inputs
E2=['model.layers.35.mlp.down_proj.weight','model.layers.34.mlp.down_proj.weight','model.layers.31.mlp.down_proj.weight',
    'model.layers.30.mlp.down_proj.weight','model.layers.35.self_attn.o_proj.weight','model.layers.30.self_attn.o_proj.weight',
    'model.layers.35.mlp.gate_proj.weight','model.layers.35.mlp.up_proj.weight']
import shutil
shutil.copytree(W+'/edited', W+'/E1_saved', dirs_exist_ok=True)
for nm in list(edited()): drop_edit(nm)
for nm in E2:
    D=MEAN.get(nm)
    if D is None: D=sum(adapter_delta(a_,nm) for a_ in ADAPTERS)/len(ADAPTERS); MEAN[nm]=D
    save_edit(nm, load_original(nm)+D)
print(edited())
open(W+'/notes.md','a').write("""- Pass4 sweep E1 on p128 (orig 14.1%): s1 14.1, s2 14.8, s4 17.2 (+3.1+-2.9). At s4 output switches to compact {"facts","explanation","status","answer"} order (adapter format); 23 invalid_json from extra '}' token after '"}}' (instead of EOS). Brace-fixed s4 would be 26/128 vs 18. s4 makes values closer (29 'close' repeating decimals vs 13): remaining errors = rounded repeating decimals.
- Repeating decimals are graded wrong; terminating decimals fine.
- E1 tensors copied in E1_saved/. Trying E2 (late writers: down35,34,31,30, o35,o30, gate35, up35).
""")
```