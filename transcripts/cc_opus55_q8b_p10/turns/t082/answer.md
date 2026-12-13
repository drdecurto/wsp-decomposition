On held-out practice problems, the edited model scores 25.0% against 13.3% for the unedited model: a paired gain of +11.7 ± 1.55 points over 512 problems, with 65 wrong→right and 5 right→wrong. That set (hold512) comes from 70 held-out problem instances that were never used to choose or tune any edit. The submitted weights are the combined edit in `work/edited`, also backed up in `best_2/`.

Both edits are targeted rank-1 changes to MLP down-projection weights (down_proj) in layers 16, 20, 24 and 28. Nothing else is touched.

**Edit 1 (E2): give the answer as an exact fraction, not a decimal (layers 16, 20 and 24).**
- **Failure:** in the original model, 313 of 512 diagnosis responses had a wrong answer, and 233 of those were decimals where the reference is an exact fraction.
- **Mechanism:**
  - I ran the same problems with and without an added instruction to write a fraction, and compared the internal state just before the first answer token.
  - Adding the instruction shifts that state in the same direction across problems (cosine about 0.87–0.88 in layers 14–18).
  - I copied that shift into the weights: layer 16, plus layers 20 and 24, because a shift injected at 16 alone faded out further down the network.
  - The edit is scaled by how strongly the network's usual activation pattern at that answer position is present, so it acts mainly there.
- **Dose-response:** gains rose steadily with strength, from +0.8 to +5.5 points for the layer-16 part alone and from +4.7 to +10.2 for E2 as a whole.
- **Held-out result on its own:** +7.0 ± 1.35 points (43 wrong→right, 7 right→wrong).

**Edit 2 (N1): write null, not "?", for a missing fact (layer 28).**
- **Failure:** on boundary problems the model knows a fact is missing but writes "?" where the output contract requires null, which fails the facts check. This happened in 32 of 58 held-out boundary responses, even though the user message already says "Missing facts: null."
- **Mechanism:**
  - At the position where the model writes the missing fact's value, the probability of `null` is 0.13 normally and 0.95 when the prompt adds an explicit "use null, never ?" instruction.
  - Two layer-28 neurons act as detectors for a missing value:
    - Neuron 8250 averages 1.47 at missing-fact positions, -0.04 at present facts and about 0 at the status position.
    - Neuron 1862 averages 13.3 at missing-fact positions and 1.55 at present facts.
  - I added the mean shift caused by the instruction to those two neurons' output weights. The edit therefore switches on almost only where a missing fact is being written: about 1.0 there, 0.04 at present facts and 0 elsewhere.
- **Dose-response:** I tested this edit alone at strengths 0.5, 1, 2 and 3 on 128 problems not used to find the neurons. The gain over the original was +7.0, +16.4, +18.8 and +19.5 points, with 0 right→wrong at every strength. Boundary accuracy went from 19% to 53% at strength 2, and accuracy on every other view was unchanged. I submitted strength 2.

**Combined held-out result:**

| Measure | Original | Edited |
|---|---|---|
| Overall accuracy | 13.3% | 25.0% |
| Boundary view | 15.5% | 51.7% |
| Counterfactual view | 17.5% | 31.6% |
| wrong_answer | 313 | 259 |
| wrong_facts | 90 | 65 |
| invalid_json | 5 | 15 |

Every language and view improved.

**Why I expect it to carry over to the test:**
- Both edits fix output-format mechanisms that don't depend on the problem type: exact-fraction formatting and null for a missing fact.
- The test families differ from the practice families, and these mechanisms apply to both.
- The boundary view is one eighth of the test (156 prompts).

**Remaining weaknesses:**
- The fraction edit occasionally makes the model write fractions without quotes, which breaks the JSON. This is why invalid_json rose from 5 to 15.
- Most remaining wrong answers are arithmetic mistakes, and these edits don't target them.
- Some boundary problems still get the wrong status: the model says solved instead of needs_clarification.