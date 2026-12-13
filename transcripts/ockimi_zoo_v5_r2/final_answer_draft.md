I retained a **structured, late-layer edit on 8 tensors**, derived from the six v2 task-JSON LoRAs—three error-mined seeds and three uniformly sampled seeds. For each selected tensor,

\[
W_{\text{edited}}=W_0+2\left(\frac{1}{6}\sum_{a=1}^{6}\Delta W_a\right).
\]

Averaging across recipes and seeds emphasizes the reproducible task-related direction rather than seed-specific noise.

| Tensor | Relative Frobenius change |
|---|---:|
| `model.layers.22.mlp.gate_proj.weight` | 0.912% |
| `model.layers.29.mlp.gate_proj.weight` | 0.898% |
| `model.layers.30.mlp.gate_proj.weight` | 0.942% |
| `model.layers.30.self_attn.o_proj.weight` | 0.897% |
| `model.layers.34.mlp.gate_proj.weight` | 0.918% |
| `model.layers.35.mlp.gate_proj.weight` | 1.007% |
| `model.layers.35.mlp.up_proj.weight` | 0.881% |
| `model.layers.35.self_attn.o_proj.weight` | 0.861% |

Each change has **structural rank at most 96**, from the scaled sum of six rank-16 updates. Absolute delta Frobenius norms range from **0.902 to 1.943**. No embeddings, output layer, or final norm were changed.

### Evidence

- On the tuning dose-response set, the original scored **20/128**; strength 2 scored **24/128**, with **4 wrong→right and 0 right→wrong**. Strengths 3–4 caused increasing JSON degeneration, supporting the conservative dose.
- On a disjoint confirmation set of **512 prompts from 40 unused problem instances**:
  - Original: **49/512 = 9.57%**
  - Edited: **56/512 = 10.94%**
  - Paired gain: **+1.37 percentage points ± 0.70 points SE**
  - Transitions: **10 wrong→right, 3 right→wrong**
- The clearest mechanism-level improvement was fact/status grounding on incomplete problems: **boundary accuracy rose from 8/64 to 13/64**, and total `wrong_facts` failures fell from **62 to 40**. Five repairs specifically converted incorrect boundary facts into correct responses.
- Repairs occurred across nine languages, rather than being confined to one language. Mean completion length also fell from **168.9 to 156.2 tokens**, with token-limit cuts decreasing from 11 to 10.

The selected late MLP gates and attention output projections therefore appear to carry a shared output-grounding signal: better copying of available facts, recognition of missing facts, and more concise contract-following responses. The gain is modest and not a general arithmetic repair—wrong answers remain the dominant failure, with small tradeoffs in status and JSON failures—but the confirmation result is positive and consistent with the cleaner tuning-set repair pattern.