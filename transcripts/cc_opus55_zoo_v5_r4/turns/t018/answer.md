The harness needs a block every turn, so I'll keep auditing the zoo metadata against the weights. This check needs no forward passes and changes nothing. For every adapter and every tensor, it compares the LoRA rank and scale with what `ZOO_INFO` claims (r16, α32, so scale 2), and records which tensors each adapter touches:

```python
import torch, collections
report = {}
for a in ADAPTERS:
    info = ZOO_INFO[a]; r_meta, alpha_meta = int(info['r']), float(info['lora_alpha'])
    ranks, scales, eff_rank, kinds = collections.Counter(), collections.Counter(), [], collections.Counter()
    for i, n in enumerate(adapter_tensors(a)):
        B, A, s = adapter_factors(a, n)
        ranks[A.shape[0]] += 1; scales[round(float(s), 4)] += 1
        kinds[n.split('.')[-2]] += 1
        if i % 42 == 0:  # sample effective rank on a few tensors
            sv = torch.linalg.svdvals((B.double() @ A.double()))[:A.shape[0] + 2]
            eff_rank.append(int((sv > sv[0] * 1e-6).sum()))
    report[a] = (r_meta, alpha_meta / r_meta, dict(ranks), dict(scales), eff_rank, dict(kinds))
    flag = '' if (set(ranks) == {r_meta} and set(scales) == {round(alpha_meta / r_meta, 4)}) else '  <-- MISMATCH'
    print(f"{a:22s} meta r={r_meta} scale={alpha_meta / r_meta:.3f} | ranks {dict(ranks)} scales {dict(scales)} "
          f"| eff_rank {eff_rank} | n={sum(kinds.values())}{flag}")
print("kinds (first adapter):", report[ADAPTERS[0]][5])
```