Edit #1 is saved on 8 tensors, mostly late-layer `gate_proj` plus L30 `o_proj` and L35 `q_proj`.

One caveat: these changes are tiny (about 0.7% each, on 8 of 252 tensors), so the output may be nearly identical to the base model. This first pass mainly shows what `generate` returns and gives a reference point.

```forward
{"type": "generate", "problems_file": "probe_ids.json"}
```