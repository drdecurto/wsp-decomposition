```python
# Hypothesis: Notice that when you average 4 orthogonal LoRA seeds (with weights summing to 1.0), the component that is aligned across seeds keeps its amplitude (~0.80), while the orthogonal components shrink by 1/sqrt(4) = 0.5, so the total norm of the average is ~0.55x-0.65x of a single adapter's norm, OR even simpler: on the top singular direction u_1 v_1^T, how aligned are the top singular vectors (u_1, v_1) across the 4 independent seeds? Let's check!
for tname in [
    "model.layers.35.mlp.down_proj.weight",
    "model.layers.31.mlp.down_proj.weight",
    "model.layers.17.mlp.down_proj.weight",
    "model.layers.35.mlp.gate_proj.weight",
    "model.layers.30.mlp.gate_proj.weight",
    "model.layers.29.mlp.gate_proj.weight",
    "model.layers.30.self_attn.o_proj.weight",
]:
    seeds_a = ['v2_mined', 'v3_mined', 'v2_mined_s2', 'v4c_8b_s3']
    us, vs, ss = [], [], []
    for a in seeds_a:
        U, S, Vh = consensus_svd(tname, {a: 1.0})
        us.append(U[:, 0])
        vs.append(Vh[0, :])
        ss.append(float(S[0]))
    # Compute cosine similarity of u_0 and v_0 across the 4 seeds (up to sign flip of SVD)
    u_cos = []
    v_cos = []
    uv_cos = []
    for i in range(4):
        for j in range(i+1, 4):
            cu = float(torch.dot(us[i], us[j]))
            cv = float(torch.dot(vs[i], vs[j]))
            u_cos.append(abs(cu))
            v_cos.append(abs(cv))
            uv_cos.append(cu * cv)
    print(f"{tname:40s} | mean S[0]={np.mean(ss):.3f} | |cos(u0)|={np.mean(u_cos):.3f} | |cos(v0)|={np.mean(v_cos):.3f} | cos(u0 v0^T)={np.mean(uv_cos):.3f}")
```