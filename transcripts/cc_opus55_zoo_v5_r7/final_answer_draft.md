**Submitted edit: E4.** It is E3, which has measured gains, plus one small rank-1 term added in the last step. That term has had no generation test yet. If the harness's transfer check below does not favour E4, I will switch back to E3, which is saved in `E3_saved/`.

**What goes wrong in the original model**
- Measured on 512 practice problems, the original scores 20.1%. Failures are mostly wrong answers (305), then wrong facts (73), wrong status (24) and cut-offs (6).
- It writes status and answer before any reasoning.
- It gives decimals instead of exact fractions: 213 of the 300 wrong answers are decimal strings. Repeating decimals like 0.333 are graded wrong; terminating decimals are fine.

**What I changed: 8 tensors, all MLP, layers 22–35**
1. **Zoo consensus direction.** For 7 tensors I took the mean change across all 13 adapters and applied it at 4× strength. Each mean is rank ≤ 13·16 (≈0.4% relative change at 1×). The tensors are the gate projections of layers 22, 29, 30, 34 and 35, and the up projections of layers 34 and 35. These are where the adapters agree most.
   - Strength sweep on 128 problems (original 14.1%): 1× gave 14.1%, 2× gave 14.8%, 4× gave 17.2%.
   - At 4× the model switches to the adapters' facts-first layout and its numbers get closer to exact.
   - The same scaling applied to the late "writer" tensors instead broke the JSON (7.8%), so I rejected that version.
2. **Stop-token fix in layer 35 down_proj (rank 1, ≈0.2% relative).**
   - Side effect of change 1: after the closing `"}}`, the model gave the extra `}` token probability ~0.98 and the end-of-sequence token ~0.02, which made the JSON invalid.
   - I found a direction in layer 35's MLP activations that picks out "end of the JSON object" positions. On held-out texts it fires about 1.0× at those positions and at most 0.2× elsewhere.
   - The fix makes that direction raise end-of-sequence over `}` by about 8 nats.
3. **New and untested: unit-suppression term in the same tensor (rank 1, ≈0.26% relative).**
   - On transfer problems, E3 often appended units inside fact and answer values, e.g. `"3693 km"`.
   - I found a second direction in layer 35 that fires at "a number just ended inside a JSON value" positions, separate from numbers in the explanation.
   - The term uses it to favour closing-quote tokens over unit tokens by about 4 nats.
   - Before the first unit is written, the gap in favour of the unit is a median of about 1.5 nats, so this should flip many cases. Decimal points and fraction slashes inside values should not be affected: where the direction fires most on them, the margin is 6.4 nats.

**Evidence (paired, same problems, greedy decoding)**
- **Held-out practice instances, n=512, fresh groups:** original 12.7%, E3 19.3%, gain **+6.6 ± 1.5** points (48 wrong→right, 14 right→wrong).
  - Boundary view improved from 0.18 to 0.40.
  - Remaining problems: 20 invalid JSON (extra brace, all of which would have been wrong answers anyway) and some repetition loops in lb and eu.
- **Transfer check, unseen families, n=512:** original 36.9%, E3 41.6%, gain **+4.7 ± 2.4** points (85 wrong→right, 61 right→wrong).
  - Wrong answers fell from 212 to 120.
  - Wrong facts rose from 60 to 108 because of the units, which is what change 3 targets.

**Why I expect it to help on the test**
- Change 1 moves the model toward the adapters' format, with values closer to exact rationals. Changes 2 and 3 repair two specific failures that change 1 introduced (no stop token, units in values).
- Both are single directions picked out from the model's activations and tested on held-out texts.
- The gain holds on held-out practice instances and on families the edit never saw.
- **Final call after the harness check:** if E4 does not do clearly better than E3 there, I will revert to `E3_saved/`, the version backed by the two measured gains above.