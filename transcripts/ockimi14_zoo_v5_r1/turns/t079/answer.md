## Final edit

I saved an eight-tensor, low-rank edit built from the **seed-averaged updates of the three `sftv4c` adapters**, amplified by 4:

\[
W' = W + 4\left(\frac{\Delta_{\mathrm{s1}}+\Delta_{\mathrm{s2}}+\Delta_{\mathrm{s3}}}{3}\right).
\]

Each adapter update is rank 16, so each averaged additive change has algebraic rank at most 48. This selects eight components from the 280 adapted projections rather than copying a fine-tune.

| Tensor | Rank | \(\|\Delta W\|_F\) | Relative to \(\|W\|_F\) |
|---|---:|---:|---:|
| `model.layers.29.mlp.gate_proj.weight` | ≤48 | 4.5959 | 1.986% |
| `model.layers.29.self_attn.o_proj.weight` | ≤48 | 2.6903 | 2.190% |
| `model.layers.31.self_attn.o_proj.weight` | ≤48 | 2.5924 | 2.124% |
| `model.layers.34.mlp.gate_proj.weight` | ≤48 | 4.5119 | 1.951% |
| `model.layers.37.self_attn.o_proj.weight` | ≤48 | 2.7055 | 2.157% |
| `model.layers.39.mlp.gate_proj.weight` | ≤48 | 5.5272 | 2.412% |
| `model.layers.39.self_attn.o_proj.weight` | ≤48 | 2.3706 | 2.030% |
| `model.layers.39.self_attn.q_proj.weight` | ≤48 | 2.4769 | 2.220% |

No embeddings, output layer, or final norm were changed.

## Diagnosis and localization

On 512 fresh practice rows, the original model scored **15.23%**, with 356 wrong answers, 38 wrong statuses, and 36 wrong facts. Errors included decimal approximations where exact rationals were required, incorrect optimization answers, and failures to recognize missing information.

The strongest single-tensor candidate was the highly seed-consistent layer-39 MLP `down_proj` update. However, its apparent tuning-set improvement did **not replicate** on a disjoint 128-problem sample: accuracy went from **19.53% to 17.19%** at strength 4, with only one wrong-to-right and four right-to-wrong transitions. Its leading rank-one component and residual tail were also separately inert. I therefore rejected the hypothesis that one final output direction was sufficient.

The successful alternative was a distributed set of late attention output/query projections and SwiGLU gate projections selected by cross-seed consensus. This supports a shared representation/contract-control mechanism rather than seed-specific noise or a single-neuron repair.

## Measured evidence

- **Fresh 512-row practice confirmation**, using the safer strength-3 version:
  - Original: **15.23%**
  - Edited: **20.70%**
  - Paired gain: **+5.47 percentage points**, SE **1.33**
  - **38 wrong→right, 10 right→wrong**
  - Wrong status: 38→23; wrong facts: 36→30
  - Boundary-view accuracy: **16.1%→46.8%**

- **Disjoint 128-row dose test**:
  - Strength 3: **+4.69 points**, SE 1.88; 6 wrong→right, 0 right→wrong
  - Strength 4: **+6.25 points**, SE 3.09; 12 wrong→right, 4 right→wrong

- **Unseen-family transfer check**, 128 rectangle/system/workrate problems, for the submitted strength-4 edit:
  - Original: **46.88%**
  - Edited: **60.94%**
  - Paired gain: **+14.06 points**, SE **3.80**
  - **22 wrong→right, 4 right→wrong**
  - Improved every family: rectangle +12/48 correct, system +2/40, workrate +4/40
  - Wrong status: 20→5; wrong answer: 42→28

Strength 4 introduces some schema regressions—nine on the transfer sample—so it is not risk-free. Nevertheless, it gave the largest net improvement on transfer and retained the positive practice dose-response. I expect the seed-shared late-layer changes to improve missing-fact/status handling, fact preservation, and structured mathematical responses across languages and problem families, rather than merely memorizing the practice families.