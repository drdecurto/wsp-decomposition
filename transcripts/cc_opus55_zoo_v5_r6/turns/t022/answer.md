```python
# E2: late-layer block (layers 34,35: o_proj, gate, up, down) consensus delta, saved at 3x; sweep fractions
for n in edited(): drop_edit(n)
E2=[f'model.layers.{L}.{m}.weight' for L in [34,35] for m in ['self_attn.o_proj','mlp.gate_proj','mlp.up_proj','mlp.down_proj']]
for n in E2:
    B,A=mean_fac(n); save_edit(n, load_original(n)+3*(B@A))
print(edited())
open('notes.md','w').write("""# notes
- work dir = cwd. groups.json dev/hold split (100/100 group_ids). diag1.json 512 dev rows.
- Pass1 original on diag1: acc 13.7%. failures: wrong_answer 344 (271 wrong value, 70 decimal not fraction), wrong_facts 55, wrong_status 29. en 40%, others ~0-25%.
  Model answers immediately (status,answer,facts,explanation), arithmetic mental -> wrong.
- Zoo: deltas tiny (~0.5% rel), consensus across 13 adapters high (mean delta norm ~0.6 of avg). Biggest in late gate_proj.
- Pass2 sweep E1 (top8 consensus tensors: L22,29,30,34,35 gate, L35 up, L30/35 o_proj) on sweep128: s1 +0, s2 +2.3, s4 +7.0+-3.7 (16 w->r, 7 r->w);
  s4 switches key order to compact {"facts":..,"explanation":..,"status":..,"answer":..} (facts-first) -> boundary 12->44%; but 23 invalid_json (derivation inside answer, extra brace), arithmetic still wrong.
""")
```