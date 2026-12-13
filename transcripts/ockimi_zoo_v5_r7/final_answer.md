**Final choice: submit the unmodified model.** I reverted all candidate edits, so the submission contains **0 changed tensors, rank 0, and 0 relative weight change**.

The most promising candidate was a five-tensor, rank-4 edit in layer 35: `mlp.gate_proj`, `mlp.up_proj`, `mlp.down_proj`, `self_attn.v_proj`, and `self_attn.o_proj`. It used the shared same-seed LoRA subspace at strength −2, with relative tensor changes of approximately 0.78–1.38%. On tuning data it repaired an `unbounded`→`infeasible` confusion and encouraged exact-rational answers, giving 20/128 versus 18/128 for the original, with two repairs and no regressions.

That result **did not replicate** on the final 512 unused problems from 70 held-out problem groups:

- Original accuracy: **73/512 = 0.1426**
- Edited accuracy: **73/512 = 0.1426**
- Paired edited-minus-original difference: **0.0000 ± 0.0039 SE**
- Transitions: **2 wrong→right, 2 right→wrong**
- Invalid JSON increased from **4 to 13**
- Token-limit truncations increased from **12 to 24**
- Mean completion length increased from **175.0 to 186.8 tokens**

It also converted two previously correct exact-rational answers into decimals. Restricting the comparison to the eight views used by the test gave a slightly negative paired difference of −0.0022.

The other tested candidates—cross-seed averaged late-MLP edits, single-adapter late-MLP edits, layer-35 MLP-only edits, layer-30 attention/MLP edits, and matched-seed late-attention edits—also failed to improve paired tuning accuracy. Consequently, I found no targeted change with positive held-out evidence. Retaining the final candidate would risk additional formatting and truncation failures without an expected accuracy gain, so I dropped it rather than claim an unsupported improvement.