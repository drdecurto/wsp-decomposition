**I'm keeping EDIT#4 as it is.** The harness transfer check, on 512 problems from families I never tuned on and never used to design the edit, gives the cleanest evidence so far. Accuracy went from 0.406 to 0.541, a paired gain of +0.135 ± 0.021 (98 wrong→right, 29 right→wrong). That is more than six standard errors above zero, and larger than every earlier measurement:

| Problems | Paired gain |
|---|---|
| Harness transfer check, 512 (fully held out) | **+0.135 ± 0.021** |
| My fresh confirmation set, 512 | +0.105 ± 0.019 |
| Held-out practice sweep, 128 | +0.125 ± 0.035 |

**What is submitted:** 8 tensors.
- **Shared fine-tune change, ×4.** The change that all 13 zoo adapters agree on, with the three seed groups balanced, applied at 4× strength. It covers the MLP gate projections in layers 22, 29, 30, 34 and 35 and the attention output projections in layers 30 and 35. Each is about 1.6–1.8% of the original tensor.
- **Two rank-1 corrections in the layer-35 MLP down projection.** Its total change is 0.89% of the original.
  - The first makes the model end the reply after the closing `"}}` instead of writing an extra `}`.
  - The second stops it appending units to numbers in facts and answers, as in `"6912 km"`.

**What improved in the transfer check:**
- **Wrong facts** fell from 53 to 10, consistent with the unit fix and with null being used for missing facts.
- **Boundary view** (missing fact, correct status is `needs_clarification`): 0.36 → 0.66.
- **Every other view** also improved.
- **Replies** were shorter (159 → 127 tokens), with fewer cut at the token limit (11 → 8).

**Weaknesses that remain:**
- **Wrong status** rose from 31 to 41.
- **Invalid JSON or wrong schema** rose from 1 to 15. Some extra-brace cases still slip past the end-of-reply fix.
- **Three languages got worse:** Arabic (0.54 → 0.34), English (0.43 → 0.37) and Italian (0.38 → 0.36). The overall gain is much larger than these losses.
- **No forward passes remain,** so I can't verify any further change. Editing now would risk losing a gain that has been confirmed three times.