**I am keeping the edit unchanged.** What gets submitted is the two rank-1 changes in `work/edited`, also saved in `best_1/`.

**The edit.** In `model.layers.27.mlp.down_proj.weight`, column 8966 changes; in `model.layers.32.mlp.down_proj.weight`, column 2609 changes. Each change is rank 1 and about 3.3% and 3.7% of the original tensor's Frobenius norm. Nothing else is touched. Each column gets a vector pointing from the output direction of `"?` towards that of `null`. The two neurons fire almost only when a problem's fact is missing (activation 13.1 vs 0.09, and 11.2 vs −1.4). This fixes the main boundary failure: the model followed the system message's "shown as ?" and wrote `"?"` where the reference wants `null`.

**This transfer check, on families I did not tune on:**
- **Overall:** accuracy went from 40.8% to 43.2%, a paired gain of +2.34 ± 1.03 points (20 wrong→right, 8 right→wrong).
- **Boundary rows:** 37.3% to 59.7%, and wrong-facts failures fell from 53 to 41.
- **Other views:** they moved by small amounts in both directions (−2 to +3 points per view). That is within noise for about 64 problems per view, and no failure category grew in a meaningful way. Invalid JSON went from 1 to 3; the 7 cut-off responses were 9 before.

**How it fits with my earlier passes:**

| Pass | Data | Paired gain ± SE | Wrong→right / right→wrong |
|---|---|---|---|
| 8 | 512 transfer_check rows | +3.12 ± 0.95 pts | 20 / 4 |
| 7 | 512 held-out practice rows | +6.45 ± 1.09 pts | 33 / 0 |
| 10 | 512 different held-out practice rows | +6.25 ± 1.07 pts | 32 / 0 |
| This check | 512 transfer_check rows | +2.34 ± 1.03 pts | 20 / 8 |

In the strength sweep, the gain rose and then levelled off at strength 1, with no losses at any strength.

**Why keep it.** The gain holds up on families I never tuned on and on two separate held-out practice sets. The mechanism is not tied to one family: the `"?"` habit comes from the system message, which is the same everywhere, and the neurons respond to "this fact is missing". So I expect a gain of a few points on the test, mostly from boundary rows, which are one view in eight. Changing the edit now could not be checked, because no forward passes remain.

**Remaining risk.** The 8 right→wrong cases include rare ones where a fact that is present but invalid (for example a perimeter of −1) gets written as `null`, plus arithmetic flips in problems whose original answer was fragile. The edit does not fix the largest failure, answers written as decimals instead of exact fractions. It also does not fix the remaining boundary rows where the model says `solved` instead of `needs_clarification`.