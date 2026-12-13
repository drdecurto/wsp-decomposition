I'm keeping a small rank-1 edit that makes the model write its `explanation` key first, before `status`/`answer`. The gain on held-out practice problems is modest and positive, about +2 points pooled, but one of the three confirmation checks showed no gain.

**Data caveat.** I could not read `practice_v2`: access was refused as outside the task's files. So everything was chosen and measured on `/cf/wsp/practice` instead. Those families are rate, energy, affine, mean, variance and product, and there are no `transfer_check` rows. As a stand-in transfer check I held out the mean and variance families. The harness's 512-problem `transfer_check` comparison will be the first test on the intended data.

**What fails.** The unedited model always writes `status` and `answer` first and the explanation last, so it commits to an answer before any reasoning. Most failures are wrong answers: 287 of 512, including 72 decimals given where an exact fraction was required. Wrong facts were next at 101.

**Evidence that order is the lever.** On the same 512 prompts, adding an instruction to write the explanation first raised accuracy from 16.4% to 35.4%. The zoo fine-tunes were also trained to write the derivation first.

**Where the decision happens.** It is the first key token after `{\n  "`. The original model gives `status` probability about 1, and `ex` (the first token of `"explanation"`) is not in its top 20.

**The edit.**
- **Tensors:** 3 of the 8 allowed, `model.layers.{31,32,33}.mlp.down_proj.weight`.
- **Rank:** each change is rank 1.
- **Read side:** a linear detector over the layer's MLP activations, fitted with ridge-LDA on teacher-forced passes. It separates the key-decision position from other JSON-key positions, nested keys and random positions.
- **Write side:** the residual direction that raises the `ex` logit relative to `status`, taking the final norm's weights into account.
- **Size:** the change is about 3.6–4.3% of each tensor's Frobenius norm. In absolute terms it is 3 × (0.0120, 0.0133, 0.0144) times the original norm.
- **Why that size:** my first version (1×) changed nothing, because I had underestimated how much the final normalization shrinks the push.
- **Files:** a copy is in `best_3x/`; the base deltas are in `editA_delta_L*.npy`.

**Causal check.** In the strength sweep (pass 7), every strength from 2× to 9× flipped 100% of outputs to explanation-first. Accuracy was +4.7 points (SE 3.1) at 2×, +6.3 (SE 2.7) at 4× and +3.9 at 6×. At 9× it fell to −2.3 and facts started to break. Pass 10 found no difference between strengths around 3×, which fits a flip that is all-or-nothing above about 1.5×.

**Paired confirmation at the chosen 3×, on problems not used to choose it:**

| Pass | Problems | Original | Edited | Gain (SE) | Wrong→right / right→wrong |
|---|---|---|---|---|---|
| 9 | 512 unseen rows, practice families | 20.3% | 23.6% | +3.3 (1.15) | 26 / 9 |
| 8 | 512, mostly held-out mean/variance | 0.2% | 2.5% | +2.3 (0.67) | 12 / 0 |
| 10 | 128 mixed | 16.4% | 16.4% | 0.0 (1.6) | 2 / 2 |

The inverse-variance pooled gain is about +2.2 (SE about 0.55). Pass 8 dominates that figure and its baseline is near zero. Without pass 8 the gain is about +2.1 (SE about 0.9).

**Side effects.**
- On variance problems the model more often answers `needs_clarification` when the problem is solvable (16 → 83 cases in pass 8).
- In the product family, LaTeX backslashes in the explanation make the JSON invalid (4 → 18 cases in pass 9).
- Wrong facts went down (62 → 46) and outputs cut at the token limit halved.

**Why I expect it to help on the test.** The edit targets one specific mechanism: committing to an answer before any reasoning. It acts only at the first-key decision, and the detector stays nearly silent at other positions. The behaviour it produces is the same one the zoo was trained into and the same one prompting showed is worth about +19 points.

However, the explanations it produces are short (mean length goes down, not up). So most of the prompting gain is not recovered, and the expected improvement is small. The test families (journey, production planning, compound interest) involve less LaTeX than the product family, so the invalid-JSON side effect should matter less there. If the harness's `transfer_check` comparison comes out negative, I would drop the edit.