**Final edit:** I am keeping one rank-1 change to one tensor, `model.layers.24.mlp.down_proj.weight`, at strength a = 1. The measured gain is small (+3.9 points, about 1.7 standard errors), so this is a modest, borderline-significant improvement.

**What goes wrong.** The unedited model got 22.9% on my first diagnostic set of 512. Most failures were `wrong_answer` (298). The model always writes the `"status"` key first and then `"answer"`, so it commits to a number before doing any working. Changing only the prompt to ask for the explanation first, with the model unchanged, raised accuracy to 37.7% (+15 points). So the failure is the order of the output: the answer comes before the derivation.

**Where the decision is made.** I ran teacher-forced passes on 256 plain prompts and 256 "derive first" prompts, read at the position where the first JSON key is chosen.
- Plain prompts always picked `status` as the first key (256/256). Derive-first prompts always picked `explanation` (256/256).
- The difference between the two sets of residual-stream states points the same way across prompts (cosine about 0.85–0.9). It grows through layers 20 to 34.
- Read through the output layer, this direction raises "Step / first" tokens and lowers "missing / lacks" tokens. It is worth about 29 nats for `explanation` over `status`.

**What I tried that failed.**
- **Zoo adapters at layer 35:** all 13 adapters' layer-35 MLP changes push the first key toward `facts`. Applying their mean edit had no effect, even at 4× strength (+0.8 points, 3 of 128 first keys changed).
- **Steering at layers 18–24 with early-layer directions:** this cost 3 to 12 points. It suppressed `status` but produced wrong key names instead of `explanation`.

**The kept edit.** It adds one rank-1 term to that weight: (layer-32 "derive first" direction) × (a layer-24 MLP neuron pattern that fires selectively at the first-key position). Its singular values confirm rank 1 (34.8, then about 1e-6). Its size is 17.9% of the original tensor's norm.

**Evidence: strength sweep on 128 held-out practice problems** (groups not used to build the edit; the unedited model scores 10.9% on them).

| Strength a | Gain vs. original | Wrong→right / right→wrong | First key is `explanation` |
|---|---|---|---|
| 0.25 | +0.8 ± 0.8 | – | – |
| 0.5 | +3.9 ± 3.0 | – | 116 / 128 |
| 1 | +3.9 ± 2.3 | 7 / 2 | 128 / 128 |
| 2 | +2.3 ± 2.6 | – | 128 / 128 |

- **Mechanism vs. dose:** the predicted behaviour (explanation-first output) follows the dose cleanly: absent in the original, 116/128 at a = 0.5, and complete from a = 1 on.
- **Where the gain comes from:** at a = 1, `wrong_answer` fell from 85 to 77 and `wrong_facts` from 24 to 18.
- **New failures:** about 7 schema or JSON errors appeared (3 `wrong_schema`, 4 `invalid_json`), and these grow at a = 2.
- **Choice of a = 1:** it gives the best balance between the accuracy gain and these new failures.

**Why I expect it to help on the test.** The edit changes the output format, not anything specific to journeys, production plans or interest, so it should carry over to other problem families. It targets the failure the diagnosis identified, at the position where the first key is decided. It moves the model into the "derive, then answer" mode that the prompt experiment showed is worth about 15 points.

**Caveats.**
- **Smaller gain than hoped:** the measured gain is much smaller than that 15-point upper bound and only about 1.7 standard errors. A rank-1 edit gets the order right but does not fully reproduce the better reasoning that the prompt produced.
- **Transfer check:** the harness's paired transfer_check run should confirm or refute that the gain holds on unseen families.