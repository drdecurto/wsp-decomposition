```python
# Hypothesis: Check what logit changes each layer's adapter delta induces on key tokens ('ex', 'facts', 'status', 'answer', '{"', '{\n', '/', 'null', 'needs', '_clarification', 'unbounded', 'infeasible').
# Wait: let's look at the output directions U of down_proj and o_proj across all layers 0..35, projected onto lm_head_scaled for those tokens!
target_toks = {
    'ex': 327,
    'facts': 68053,
    'status': 2829,
    'answer': 9217,
    '{"': 4913,
    '{\n': 515,
    '/': tok.encode('/').ids[0],
    'null': tok.encode('null').ids[0],
}
print("Target token IDs:", target_toks)

# For each layer and module (o_proj, down_proj), let's see the projection of U[:, 0] and U[:, 1] onto these target tokens
target_vecs = {k: lm_head_scaled[v] for k, v in target_toks.items()}

rows_proj = []
for l in range(36):
    for mod in ['self_attn.o_proj', 'mlp.down_proj']:
        name = f"model.layers.{l}.{mod}.weight"
        U, S, Vh = consensus_svd(name, ens_weights)
        # Check max abs projection of S[0]*U[:,0] and S[1]*U[:,1] onto target_vecs
        d0 = S[0] * U[:, 0]
        d1 = S[1] * U[:, 1]
        projs0 = {k: (vec @ d0).item() for k, vec in target_vecs.items()}
        projs1 = {k: (vec @ d1).item() for k, vec in target_vecs.items()}
        max_p = max(max(abs(v) for v in projs0.values()), max(abs(v) for v in projs1.values()))
        if max_p > 1.5 or l >= 28:
            rows_proj.append({
                'L': l, 'mod': mod.split('.')[1], 'S0': round(S[0].item(), 3), 'S1': round(S[1].item(), 3),
                'ex_0': round(projs0['ex'], 2), 'facts_0': round(projs0['facts'], 2),
                'stat_0': round(projs0['status'], 2), 'ans_0': round(projs0['answer'], 2),
                'ex_1': round(projs1['ex'], 2), 'facts_1': round(projs1['facts'], 2),
                'stat_1': round(projs1['status'], 2), 'ans_1': round(projs1['answer'], 2),
            })

print(pd.DataFrame(rows_proj).to_string(index=False))
```