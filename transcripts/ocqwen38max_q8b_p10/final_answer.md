Final submitted change: one edited tensor, **`model.layers.35.mlp.down_proj.weight`**. No other tensors are edited.

### What I changed

I kept **edit_v1**, a targeted edit of layer 35’s MLP `down_proj`. It modifies only a small set of MLP neurons that were selected from teacher-forced activations as being selectively active in the contexts I wanted to repair:

- **Null-fact repair direction**: for the top “null-selective” L35 MLP neurons, their `down_proj` columns are nudged by `beta_null = 3.0` times a unit output direction that favors the token `' null'` over the competing missing-fact tokens such as `' "?"'`, `' ?'`, `'?'`, and `' "'`. This was intended to help boundary-view problems output `null` for missing facts instead of `"?"`.
- **Fraction/slash direction**: for the top “slash-selective” L35 MLP neurons, their `down_proj` columns are nudged by `beta_slash = 2.0` times a unit output direction favoring `'/'`, intended to help answer values be emitted as exact rational strings rather than decimals.

The edit is small and local: it is not a global scaling of a tensor and does not touch the final norm, embeddings, or LM head.

### Evidence

I evaluated this exact edited tensor with a paired `"both"` generation pass on a **held-out practice set of 510 prompts** from 102 group_ids that had not been used to choose the edit. The set had 5 views per group, including `boundary`, spread over all six practice families.

Result:

- Original accuracy: **0.1373**
- Edited accuracy: **0.1412**
- Paired difference edited − original: **+0.0039** accuracy, i.e. **+0.39 points**
- Paired standard error: **0.0028**, i.e. **0.28 points**
- Flips: **2 wrong → right**, **0 right → wrong**

The two fixed examples matched the intended mechanisms:

1. An affine boundary problem where the original model incorrectly answered `"solved"` with `"x": "?"` became `"status": "infeasible"` with empty answer, which is the correct contract for an inconsistent linear equation.
2. An affine paraphrase problem where the original model produced a wrong long decimal now produced the exact value matching the gold rational answer.

I also tested a later variant, edit_v3, on the same held-out set in forward pass 9. It was harmful: paired difference **−0.0039**, with **0 wrong→right** and **2 right→wrong**, and it specifically degraded boundary accuracy. I therefore dropped edit_v3 and retained edit_v1.

### Why I expect it to help on the unseen test

The test uses new problem families but the same output contract, languages, and views. The dominant failures in practice were not family-specific arithmetic alone; they included recurring output-contract and representation failures:

- boundary views require missing facts to be written as JSON `null`, but the model often writes `"?"`;
- solved answers must be exact rational strings, but the model often writes decimals or integers.

Edit_v1 targets those mechanisms directly at a late layer where residual-stream contributions can change the next-token preference without rewriting the model’s general reasoning. The paired held-out evidence shows no regressions and two repairs aligned with those mechanisms, so it is the best supported edit among the candidates I causally tested.