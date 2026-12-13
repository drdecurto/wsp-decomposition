```python
# Wait: in Run 83, why is `frob_d32` (~1.54) LARGER than `frob_v3` (~1.26)?!
# Aha! Remember in Run 67 when we printed `u[0]` of `v2_mined` vs `v3_mined`?
# Wait: for a rank-16 LoRA matrix `Delta = B @ A`, the matrix `Delta` itself does NOT have a sign ambiguity (`B @ A` is uniquely defined!).
# Why was `||Delta_v3 - Delta_v2|| = 1.54` when `||Delta_v3|| = 1.26` and `||Delta_v2|| = 1.35`?
# Because `||X - Y||^2 = ||X||^2 + ||Y||^2 - 2 <X, Y>`! When `<X, Y> / (||X|| ||Y||) = 0.30`, `||X - Y||^2 = 1.26^2 + 1.35^2 - 2*0.30*1.26*1.35 = 2.39 = 1.54^2`!
# That's just the orthogonal seed noise between two independent runs (`v3` and `v2`)!
# How do we separate TRUE systematic difference between `v3` (status-diverse) and `v2` (standard) from random seed noise?
# By comparing:
#   - Between-group similarity: `cos(v3_mined, v3_random)` vs `cos(v3_mined, v2_mined)`!
#   - Or by averaging across seeds first (`v2_mean = (v2_random + v2_random_s1 + v2_random_s2 + v2_mined + v2_mined_s1 + v2_mined_s2)/6`, `v3_mean = (v3_random + v3_mined)/2`) and looking at where `v3_random` and `v3_mined` AGREE with each other on `(v3 - v2_mean)`, i.e. the inner product `<v3_mined - v2_mean, v3_random - v2_mean>`!
# THAT is a statistically exact way to isolate the true `v3` (status-diverse) effect from random seed variance:
# If `v3_mined - v2_mean` and `v3_random - v2_mean` have a large POSITIVE inner product on a tensor, that tensor genuinely changed in the same direction in BOTH `v3_mined` and `v3_random` relative to `v2`!
# Similarly, we can compute `<v2_mined - v2_random_mean, v2_mined_s1 - v2_random_mean>` to see which tensors carry the `mined` (error-focused) curriculum effect!
# And `<v4c_s1 - v2_mean, v4c_s3 - v2_mean>` to see which tensors carry the `v4c` (prose + GSM8K teacher) effect!

# Let's run this exact variance-decomposition across all 252 tensors!
w_v2_6 = {'v2_random': 1/6, 'v2_random_s1': 1/6, 'v2_random_s2': 1/6, 'v2_mined': 1/6, 'v2_mined_s1': 1/6, 'v2_mined_s2': 1/6}

def get_ens_ba(w_dict, name):
    Bs, As = [], []
    for a_name, w in w_dict.items():
        if w == 0: continue
        B, A, scale = adapter_factors(a_name, name)
        s = w * scale
        sign = 1.0 if s >= 0 else -1.0
        Bs.append(B.float() * math.sqrt(abs(s)))
        As.append(A.float() * (sign * math.sqrt(abs(s))))
    return torch.cat(Bs, dim=1), torch.cat(As, dim=0)

v3_signal_rows = []
for name in adapter_tensors(ADAPTERS[0]):
    parts = name.split('.')
    L = int(parts[2])
    mod = '.'.join(parts[3:5])
    # D1 = v3_mined - v2_6, D2 = v3_random - v2_6
    w_d1 = dict(w_v2_6); w_d1['v3_mined'] = 1.0
    for k in w_v2_6: w_d1[k] = -1/6
    w_d2 = dict(w_v2_6); w_d2['v3_random'] = 1.0
    for k in w_v2_6: w_d2[k] = -1/6
    B1, A1 = get_ens_ba(w_d1, name)
    B2, A2 = get_ens_ba(w_d2, name)
    ip_v3 = trace_inner(B1, A1, B2, A2)
    n1 = math.sqrt(max(0.0, trace_inner(B1, A1, B1, A1)))
    n2 = math.sqrt(max(0.0, trace_inner(B2, A2, B2, A2)))
    cos_v3_diff = ip_v3 / (n1 * n2 + 1e-12)
    # Also check overall consensus signal: inner product between v3_mean and v2_6
    Bv2, Av2 = get_ens_ba(w_v2_6, name)
    Bv3, Av3 = get_ens_ba({'v3_mined': 0.5, 'v3_random': 0.5}, name)
    ip_shared = trace_inner(Bv2, Av2, Bv3, Av3)
    v3_signal_rows.append({
        'name': name, 'L': L, 'mod': mod,
        'shared_norm': round(math.sqrt(max(0.0, ip_shared)), 4),
        'v3_spec_norm': round(math.sqrt(max(0.0, ip_v3)), 4) if ip_v3 > 0 else 0.0,
        'cos_v3_diff': round(cos_v3_diff, 4)
    })
gc.collect()
df_v3sig = pd.DataFrame(v3_signal_rows)
print("Top 20 tensors by v3_spec_norm (reproducible v3 status-diverse specific signal across v3_mined and v3_random):")
print(df_v3sig.sort_values('v3_spec_norm', ascending=False).head(20).to_string(index=False))
print("\nTop 20 tensors by shared_norm (reproducible shared signal between v2_6 and v3_2):")
print(df_v3sig.sort_values('shared_norm', ascending=False).head(20).to_string(index=False))
```