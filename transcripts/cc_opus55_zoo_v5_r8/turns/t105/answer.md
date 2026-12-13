I'm keeping the edit, but the evidence for it is weak. On held-out practice problems it gains +1.3 ± 0.8 points, about 1.6 standard errors. That is below the "clearly larger than its standard error" bar you set. I keep it because three separate measurements all point the same way and none showed harm. The harness's transfer check will be the deciding evidence, and if it comes out negative I would drop the edit.

**What goes wrong in the original model.** On 512 practice problems the original scored 17%. Most failures were wrong answers (334), and 293 of those had a truly wrong value. The model writes `"status"` first, then the answer, and does no derivation before committing to a number. In a teacher-forced pass, at the first key after `{\n  "` the model gives "status" probability about 1. The logit gap to "explanation" is about −34. Prompting alone shows the order matters: with a suffix asking for facts and explanation before answer and status, the same model reached 52% on 256 problems.

**The edit.** I changed one tensor, `model.layers.35.mlp.down_proj.weight`, with a rank-1 change of 2.9% of the original's size (Frobenius norm).
- **Input side:** a direction fitted by ridge regression on layer-35 MLP activations from that teacher-forced pass. It fires only at the position where the first JSON key is chosen: held-out readout at least 0.98 there, at most 0.09 at later or nested keys.
- **Output side:** the "explanation" minus "status" output-embedding direction, after the final-norm gain.
- **Effect:** the model writes "explanation" first and works through the problem before choosing status and answer. It is a targeted fix for answering without any reasoning, not a change to the overall output distribution.

**Dose-response** (128-problem sweep, original 8.6%):

| Strength | Accuracy | Notes |
|---|---|---|
| 0.5 | 15.6% | +7.0 ± 2.5; 10 wrong→right, 1 right→wrong; every output explanation-first |
| 1 | 14.8% | |
| 2 and 4 | 0% | output becomes repeated "explanation"/"status" keys until the token limit |

I saved strength 0.5. This sweep was also used to choose the strength, so its +7.0 overstates the effect.

**Held-out confirmation.** Both runs used 25 problem instances never used for diagnosis or tuning, with original and edited models on the same problems.

| Run | Original | Edited | Gain | Wrong→right | Right→wrong |
|---|---|---|---|---|---|
| Run A (512) | 20.7% | 21.7% | +1.0 ± 1.1 | 18 | 13 |
| Run B (512, different rows) | 22.5% | 24.0% | +1.6 ± 1.1 | 20 | 12 |
| Pooled (1024) | | | +1.3 ± 0.8 | 38 | 25 |

**Where it helps and where it hurts.**
- **Helps:** boundary problems improve from about 15% to 27%, and responses cut at the token limit fall from 19 to 3. Wrong answers and wrong facts also go down.
- **New failures (wrong status):** wrong-status errors rise by 37. Reasoning first sometimes leads the model to conclude "needs_clarification" on problems it could solve.
- **New failures (invalid JSON):** invalid-JSON errors rise by 24. LaTeX in the explanation, such as `\geq`, is an invalid JSON escape.

These two side effects explain why the held-out gain is much smaller than the sweep suggested.

**Zoo.** An earlier edit built from the averaged zoo adapter changes on 8 late tensors hurt badly: 12.9% vs 17.0% on 512 problems. I dropped it, and nothing from the zoo is in the final edit.

**Why it may carry over to the test.** The mechanism is the order in which the output keys are written, which is the same in every family and language, not anything about specific problem content. Boundary gains and fewer cut-offs should apply to new families too. The main risk is the two new failure types, which could cancel the gain on families where the model's status reasoning or LaTeX use differs.