I'm submitting one edited tensor, `model.layers.24.mlp.down_proj.weight`. On held-out problem instances it raised accuracy from 19.7% to 26.8%, a paired gain of +7.0 ± 1.8 points (60 wrong→right, 24 right→wrong, n = 512). Its effect on unseen families has not been checked, so the harness's transfer_check comparison should decide whether to keep it.

**Data caveat.** The kernel did not give me practice_v2. It gave me `wsp/practice`, whose families are rate, energy, affine, mean, variance and product, plus a `units` view, and it has no transfer_check rows. All tuning and held-out confirmation used those rows. The held-out sample turned out to contain only rate, energy, affine and mean, so nothing here tests unseen families.

**What goes wrong.** The original model scored 22% on 512 diagnosis problems. Most failures were wrong answers (318 of 512):
- About 109 were decimal approximations of the right value, such as `2736.1304…` instead of `62931/23`.
- The rest were wrong mental arithmetic carried out in decimals.

The model writes the answer before the explanation. It keeps a fraction only when it is already irreducible; otherwise it divides out. When I added an explicit "write an exact fraction p/q from the given numbers" line to the prompt, accuracy rose to 57%. So the failure is a format decision, not missing knowledge.

**The edit.**
- **Direction:** I compared the residual stream at layer 24 with and without that instruction, at the position where the answer value starts (389 matched pairs). The mean difference has norm 56, against a typical residual norm of 180, and points consistently across problems.
- **Carrier:** I fitted a ridge readout over layer-24 MLP activations that is about 1 at every token position (5th–95th percentile 0.86–1.03 on held-out positions).
- **Update:** The change is that difference vector times that readout, scaled by 1.5. It acts as a bias that adds the instruction's effect at every position, so the model behaves as if it had been told to write exact fractions. It is a single specific direction, not a change to output sharpness.

**Dose-response** (128 problems):

| Strength | Fraction-form answers | Wrong answers | Accuracy |
|---|---|---|---|
| 0 (original) | 9% | 82 | 21.1% |
| 0.5 | — | 78 | 21.1% |
| 1 | — | 75 | 21.1% |
| 2 | 38% | 53 | 23.4% |

Strength 2 also produced 22 runaway digit loops (strings of `000…`) that hit the 512-token limit.

**Confirmation at strength 1.5** (512 problems from held-out problem instances, never used for choosing anything): wrong answers fell from 338 to 252. The gain covers most languages and views, including counterfactual (0.18→0.41), distractor and base. There are real costs:
- Responses cut at the token limit rose from 10 to 39.
- Boundary accuracy fell from 0.31 to 0.16.
- Wrong facts rose from 38 to 54.

**Earlier attempt, now removed.** A rank-1 edit to layer 34 turned out to be keyed on the first-key position `{\n  "`. It made every response loop and score 0, so I dropped it entirely.

**Why it should help on the test.** The mechanism is "state exact rational answers as fractions instead of computing decimals." The output contract requires exact rationals for every family, so this should carry over to unseen families. The risks are the boundary drop and the token-limit cuts.