I'm keeping the edit. The automatic transfer check failed, so it has still not been tested on unseen families.

**Why the check failed.** The harness looks up transfer_check ids from practice_v2. My kernel only had `wsp/practice`, whose ids differ and which has no transfer_check rows. All 512 ids were unknown, so no comparison was run. This is the same data mismatch I flagged earlier: the task describes journey, production and interest problems, but I worked on rate, energy, affine, mean, variance and product, plus a `units` view.

**The edit.** Only `model.layers.24.mlp.down_proj.weight` is changed. I added an outer product, scaled by 1.5:
- **The vector** is the mean difference in the layer-24 residual stream between prompts with and without an "write each answer as an exact fraction p/q; never decimals" instruction. It was measured at the position where the answer value starts (389 matched pairs; norm 56 against a typical 180; consistent across problems).
- **The readout** is a ridge readout over layer-24 MLP activations that is about 1 at every token position (held-out 5th–95th percentile 0.86–1.03).

In effect it adds the instruction's internal effect everywhere, without changing the prompt.

**The failure it fixes.** The original model mostly fails by computing decimals: about 109 of 318 wrong answers were decimal approximations, and the rest were decimal arithmetic slips. The output contract needs exact rationals. With the instruction written into the prompt, accuracy went from 22% to 57%.

**Evidence.**
- **Mechanism:** on 128 problems, raising the strength through 0, 0.5, 1 and 2 increased fraction-form answers from 9% to 38% and cut wrong answers from 82 to 75 to 53.
- **Confirmation:** a paired comparison on 512 problems from held-out problem instances never used for choosing anything gave 19.7% for the original and 26.8% for the edit, +7.0 ± 1.8 points. That is 60 wrong→right against 24 right→wrong. The held-out sample covered only rate, energy, affine and mean.

**Costs, measured on the same 512.**
- Responses cut at the 512-token limit rose from 2% to 7.6%, mostly runaway digit strings.
- Boundary accuracy fell from 0.31 to 0.16, so missing facts get filled in more often.
- Wrong facts rose from 38 to 54.

**Why I keep it.** Writing answers as exact fractions built from the given numbers is what the contract requires for every family. So I expect the mechanism to carry over, and the held-out gain is about four standard errors. The risk is that the test families are not the ones I measured. If their answers are mostly integers, or their boundary view matters more, the net gain could be smaller or negative. The previous layer-34 edit, which broke the output format, has been removed. A backup of the submitted tensor is in `work/best_1`.