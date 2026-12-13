Saved: 7 consensus tensors at 4× plus the rank-1 fix in `layers.35.mlp.down_proj` (0.52% of the tensor's norm). Predicted shift is +20 to +25 nats toward `<|im_end|>` at the target positions and ≤ 0.81 elsewhere. The sweep strengths are relative to the saved edit, so 0.5 / 0.75 / 1 correspond to consensus a = 2 / 3 / 4 on the same 128 problems as pass 2.

```forward
{"type": "sweep", "strengths": [0.5, 0.75, 1], "problems_file": "sweep_ids.json"}
```