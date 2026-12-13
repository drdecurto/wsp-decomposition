Grades on non-boundary views don't change. Their texts do change somewhat (20 of 56 at a=1, 26 at a=2), presumably in the free-form explanation. I'll take a=2 as the compromise: it removes nearly all "?" placeholders, while a=3 adds little and perturbs more. What remains on boundary is mostly wrong status, which this edit doesn't address.

Now I'll combine E2 (L16/L20/L24 from best_1) with N1 at a=2 (L28) for the final held-out confirmation on hold512, the same set as pass 7.

```python
# Final candidate: E2 (best_1 tensors) + N1 at strength 2 on L28; save, back up to best_2
import shutil
for n in ['model.layers.16.mlp.down_proj.weight','model.layers.20.mlp.down_proj.weight','model.layers.24.mlp.down_proj.weight']:
    save_edit(n, load_file(f'best_1/{n}.safetensors')[list(load_file(f'best_1/{n}.safetensors').keys())[0]])
N1s2=W28o+2*torch.outer(dvec,torch.tensor(key))
save_edit('model.layers.28.mlp.down_proj.weight', N1s2)
print(edited(), (load('model.layers.16.mlp.down_proj.weight')-load_original('model.layers.16.mlp.down_proj.weight')).norm().item())
shutil.copytree('edited','best_2',dirs_exist_ok=True)
with open('notes.md','a') as f: f.write("""
- Boundary failure: model writes "?" for missing fact instead of null (32/58 boundary in hold). Pass8 TF (dev): p(null) at missing-value pos 0.13 plain vs 0.95 with hint; L28 neurons 8250 (miss 1.47 / pres -0.04) & 1862 (13.3/1.55) = selective missing-slot detectors.
- N1: L28 down_proj cols 8250,1862 += hint shift md28 (gate=1 at miss, .04 pres, 0 status). Pass9 sweep (72 bnd+56 other, N1 alone): a=.5 +7.0, 1 +16.4(21/0), 2 +18.8(24/0), 3 +19.5(25/0); boundary 19->53%; other views unchanged.
- Final candidate best_2 = E2(a1.5) + N1(a=2). Pass10 = hold512 both.
""")
json.dump(json.load(open('hold512.json')),open('hold512_p10.json','w'))
```