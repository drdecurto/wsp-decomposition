Rebuilt and saved the reported edit unchanged: eight rank-1 updates to `model.layers.{22..29}.mlp.gate_proj.weight`.

For each tensor, I computed the equal-weight mean full LoRA delta across `v2_mined`, `v2_mined_s1`, and `v2_mined_s2`, extracted its leading singular component \(s_1u_1v_1^\top\), and added \(8s_1u_1v_1^\top\) to the original weight.

The resulting relative Frobenius changes range from **2.6859% to 3.3822%**, matching the report’s **2.69–3.38%** range. No tuning or forward-pass-based modification was performed.