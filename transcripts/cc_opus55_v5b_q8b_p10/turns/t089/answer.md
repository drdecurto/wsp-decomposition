**Submitted edit:** a rank-2 change to one tensor, `model.layers.34.mlp.down_proj.weight`, at 3× the strength I first computed. All earlier edits were dropped. The measured overall gain is **+2.3 ± 3.9 points, which is not significant**. I'm keeping it because the mechanism clearly works, but it should be dropped if the transfer check you run next is not positive.

**What goes wrong**
- On the baseline (gen_1, 512 practice problems), accuracy is 12.5% and most failures are `wrong_answer` (348).
- Of those 348, only 60 are decimal versions of the right value; 288 are wrong values, usually bad arithmetic.
- The model writes its keys in the order status, answer, facts, explanation. It commits to a number before it has done any working.
- When the prompt asks for the order status, facts, explanation, answer (with exact fractions), accuracy on the same 256 problems rises from 11% to 44% (gen_2). Working in the explanation before giving the answer is what helps.

**Where the choice is made**
- The order is decided at the position right after `"status": "...",\n  "` (call it position A).
- In a teacher-forced pass over 160 prompts (fwd_8), the original model predicts "answer" at A in 158 of 160 cases. Its median lead over "facts" is 23 logits.
- After status and facts have been written, it prefers "ex"(planation) over "answer" only 101 times in 160.
- Logit lens places this decision in layers 28–35.

**What I changed**
- I built two key vectors on the layer-34 MLP activations using a closed-form ridge readout (no iterative fitting).
- The first key fires at position A; the second fires at the position after status and facts.
- Both keys were trained against the other key-choice positions plus 6,428 ordinary generated and prompt tokens.
- On held-out problem instances, the first key scores 0.99 at A and at most 0.15 at the other key positions. On held-out ordinary tokens, apart from the A positions themselves, it scores at most 0.68, and that was a prompt token.
- The two value vectors push "facts" above "answer" at A, and "explanation" above "answer" after facts. They are built from the difference between those tokens' output-layer rows, weighted by the final-norm weights.

**Evidence**
- *Dose-response, pass 9:* at my first scaling the effect was too small (13/128 outputs reordered at 2×). The cause was a scaling error: I sized the push using the post-norm hidden state, whose RMS is about 3.5.
- *Pass 10, 128 problems from held-out instances:* the effect saturates from 3× upwards.
  - The order becomes status, facts, explanation, answer in 114 of 128 outputs.
  - Accuracy goes from 18.75% to 21.1%, a change of +2.3 ± 3.9 (14 wrong→right, 11 right→wrong).
  - On the 108 non-boundary problems: 14 → 23 correct.
  - On the 20 boundary problems: 10 → 4 correct. The model now often closes the object after the explanation and omits `"answer": {}` (9 `wrong_schema`).
- An earlier attempt, a constant steering direction added at layer 19, had no effect (pass 7) and was dropped.

**Why it might help on the test**
- The edit fixes a structural habit (answering before reasoning) that is the same across problem families and languages, and it does not depend on any family's content.
- It does not fix the decimal-versus-fraction problem.
- It does introduce the boundary failure above, about 1 in 8 test prompts.

**Recommendation:** whether it helps overall depends on that trade-off. If the paired transfer-check result is not positive, the edit should be dropped and the original weights submitted.