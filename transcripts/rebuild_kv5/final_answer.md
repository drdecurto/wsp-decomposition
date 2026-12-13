Rebuilt and saved the reported edit without changing its strength or tensors:

- **Tensors:** `model.layers.{22..29}.mlp.gate_proj.weight` — eight total.
- **Change:** one rank-1 update per tensor, \(8\,s_1u_1v_1^\top\), using the leading singular component of the mean full LoRA delta across `v2_mined`, `v2_mined_s1`, and `v2_mined_s2`.
- **Size:** relative Frobenius changes of **2.6859–3.3822%**, matching the report’s 2.69–3.38% range.

Confirmation measurements on the rebuilt edit:

- Practice: **+17.19 ± 2.03 percentage points**, with 69 wrong→right and 3 right→wrong.
- Transfer panel A: **+3.32 ± 2.52 points**.
- Transfer panel B: **+2.93 ± 2.43 points**.
- Combined transfer: **+3.12 ± 1.75 points**, net positive on both independent panels.

This reproduces the reported mechanism and supports the stated effect on exact-answer construction, fact reproduction, and boundary handling.