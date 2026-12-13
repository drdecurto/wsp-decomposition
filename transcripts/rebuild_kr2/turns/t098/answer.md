```python
# Verify the reconstruction invariants and identify the preserved 256-row confirmation panel for one paired check.
ids=json.load(open(WORK+'/confirm256_ids.json'))
print(type(ids),len(ids),ids[:3])
print('edited',edited())
for rec in rebuild_info:
    n=rec['name']; W=load_original(n); E=load(n)
    print(n, 'shape',tuple(E.shape),'dtype',E.dtype,'finite',bool(torch.isfinite(E).all()),'saved_rel_pct',round(rec['saved_pct'],6))
with open(WORK+'/notes.md','w') as f:
    f.write('# Rebuild\n\nReconstructed the reported 8-tensor, rank-8-per-tensor residual-writer edit.\n\n')
    f.write('For each tensor, computed compact left singular spectra U_i,S_i of the six adapters (three mined seeds and three mixed-recipe seeds), normalized each spectrum to unit Frobenius norm, concatenated U_i diag(S_i/||S_i||), and took the top 8 left singular vectors. Projected v2_mined onto those output directions and applied strength 3.\n\n')
    for r in rebuild_info: f.write(json.dumps(r)+'\n')
    f.write('\nAll saved percentages round to the report; total low-rank footprint = 647,168. No forward passes used yet.\n')
print('notes written')
```