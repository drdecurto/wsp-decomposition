```python
# Build steering edit: layer-19 down_proj += outer(v20, k19); v20 = mean(h_var - h_orig) at L20, k19 = constant-on mean direction
mu19=Ms[19].astype(np.float32).mean(0); k19=torch.tensor(mu19/(mu19@mu19))
v20=torch.tensor((Hs[20][iv]-Hs[20][io]).mean(0))
# check key response at first(sink) token and generic tokens? unknown; check sanity via fwd_6 values
print('k19 norm',k19.norm().item(),'v20 norm',v20.norm().item())
drop_edit('model.layers.34.mlp.down_proj.weight')
W0=load_original('model.layers.19.mlp.down_proj.weight')
save_edit('model.layers.19.mlp.down_proj.weight', W0+torch.outer(v20,k19))
torch.save({'k19':k19,'v20':v20},W+'/steer19.pt')
open(W+'/notes.md','a').write("""
- Pass5 sweep (128 tune, sweep1_ids.json) of L34 rank-1 'explanation-first' edit: s0.5 +4.7pt (se 2.7, 9 w->r 3 r->w, but 22 wrong_schema), s1/s2 -> 0% (repeated "explanation" keys, cut at max). Key not selective; dropped.
- Diagnosis detail: of 348 wrong_answer in gen_1, only 60 are decimal approximations of right value; 288 are wrong values (bad arithmetic, mean/variance/product 0%). gen_2 prompt (explain first, exact fractions) fixes many: 11%->44% on same 256.
- Pass6 TF (fwd_6): orig vs variant prompt, last pos at response start and decision A. At A: orig->'answer' 160/160, variant->'facts' 160/160. Steering v = mean(h_v-h_o): consistent (mean cos 0.62-0.68) at L16-32; |v20|=16 vs |h|=89.
- Layer-19 MLP mean-activation direction is near-constant (proj sd 0.14) -> usable as always-on key.
- Edit 2: W19_down += outer(v20, k19), k19=mu19/|mu19|^2 (saved steer19.pt). Implements the 'explain-first, exact fractions' instruction state as a built-in bias.
""")
print(edited())
```