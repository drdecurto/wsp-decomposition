**Final submission: the unedited Qwen3-8B weights.** No tensors are modified, because no edit I tested gave a gain clearly larger than its standard error on held-out data. The output `[]` from my last Python run confirms there are no saved edits.

## What goes wrong

- **Baseline:** 12.5% accuracy on 512 tuning problems, almost all failures being wrong answers (348 of 448).
- **Mechanism:** the model writes the `answer` key straight after `status`/`facts`, before `explanation`. It commits to a number before doing any working.
- **Arithmetic, not formatting:** only 60 of the 348 wrong answers were decimal versions of the right value. The other 288 were simply wrong values, and the mean, variance and product families scored 0%.
- **Causal check:** I changed only the user prompt to ask for the order status, facts, explanation, answer, with exact fractions. On the same 256 problems accuracy rose from 11% to 44%. So the gap is mainly about reasoning before answering.
- **Where the choice is made:** a logit lens and teacher-forced activations show the choice between `answer` and `explanation` forms in layers 28–35. At the decision point, the original model picks `answer` in 158–160 of 160 cases.

## Edits tried

1. **Rank-1 change to the layer-34 MLP output, pushing `explanation` over `answer`.**
   - At half strength: +4.7 points (standard error 2.7), but with 22 broken-schema outputs.
   - At strength 1–2: accuracy collapsed to 0%, because the model repeated the `explanation` key until it hit the token limit. The trigger fired at too many positions, so I dropped it.
2. **A constant "explain-first" direction written into the layer-19 MLP output, taken from the prompt-variant contrast.** No effect (11.7% vs 10.9%), so I dropped it.
3. **Rank-2 change to the layer-34 MLP output, with selective triggers fitted by ridge regression for the decision positions.**
   - It reordered the output as intended in 114 of 128 held-out cases.
   - Held-out practice: +2.3 points (standard error 3.9).
   - Transfer check on the other families: +1.2 points (standard error 2.3), with 71 problems going wrong→right and 65 right→wrong.
   - It cost the boundary view heavily (37% → 10%): after writing the explanation, the model often dropped the required `"answer": {}`. Schema errors rose from 0 to 48.

## Why I am submitting the original

Edit 3 does change the behaviour it targets, but the net gain on unseen families is within noise. It also breaks the output contract on boundary problems.

A better repair would keep the reordering but also make sure the empty `answer` key is still written after the explanation when the status is `needs_clarification`. I had no forward passes left to build and test that safely, so I chose the original over a change whose benefit I could not show.