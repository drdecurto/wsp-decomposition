```python
# Hypothesis: only the most seed-consistent late down_proj directions are causal; eight high-agreement tensors at 4x, with layer-35 consensus, should outperform the arbitrary distributed set.
# Candidate C: replace low-agreement early layers 10/16 with high-agreement 24/31; use norm-matched seed consensus at 35 to reduce noise.
new_layers=[22,23,24,28,30,31,34,35]
for n in edited(): drop_edit(n)
for l in new_layers:
    n=f'model.layers.{l}.mlp.down_proj.weight'
    if l==35:
        ds=[adapter_delta(a,n).float() for a in ['v4c_8b_s1','v4c_8b_s2','v4c_8b_s3']]
        d=sum(ds)/3
        d*=float(ds[0].norm()/d.norm())  # preserve effective per-tensor magnitude, average only direction
    else:
        d=adapter_delta('v4c_8b_s1',n).float()
    save_edit(n,load_original(n)+4*d)
    print(l,'rel',round(float((4*d).norm()/load_original(n).norm()),5),'rank',int(torch.linalg.matrix_rank(d)))
with open(WORK+'/notes.md','a') as f:f.write('- Candidate C saved: v4c down_proj 4x at layers 22,23,24,28,30,31,34,35; layer35 direction averaged across three v4c seeds then rescaled to seed-1 norm (rank<=48); all others rank16. Selection by cross-seed delta cosine (0.31-0.44), replacing weak-agreement layers 10/16/32.\n')
print(edited())
```