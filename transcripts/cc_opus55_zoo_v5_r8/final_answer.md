I'm submitting the edit unchanged: one rank-1 change to `model.layers.35.mlp.down_proj.weight`, 2.9% of the tensor's size.

**Transfer check.** On 512 problems from families I never tuned on, the edited model scored 51.8% against the original's 40.6%. That is a paired gain of +11.1 ± 1.9 points, about 5.7 standard errors, with 81 wrong→right and 24 right→wrong. This settles the doubt from my last reply, where the practice held-out gain was only +1.3 ± 0.8.

**What the edit does.** At the one position where the first JSON key is chosen, it makes the model write "explanation" instead of "status". The model then works through the problem before committing to a status and an answer, instead of guessing a number first. The ridge readout that triggers it fires only at that position (at least 0.98 there, at most 0.09 at later or nested keys). The output direction is "explanation" minus "status".

**Why I expect it to help on the test.** The mechanism is about key order, which is the same in every family and language, so it should carry over, and the transfer families confirm that.
- **Wins:** wrong answers fall from 206 to 156, wrong facts from 54 to 38, and responses cut at the token limit from 11 to 3.
- **Breadth:** gains appear in every view and in 11 of 13 languages.

**Known costs.**
- **Status errors:** wrong-status errors rise from 31 to 49, the same pattern as on practice. Reasoning first sometimes leads the model to call a solvable problem "needs_clarification".
- **Italian and Portuguese:** Italian dropped from 38% to 24% and Portuguese slightly, from 54% to 49%. Each language has only about 40 problems, so this may be noise, but it is a real risk.

**Why I didn't change it further.** No forward passes remain to check a change. A higher strength was shown to break the output (0% at strengths 2 and 4), and a lower one would only mix the two key orders. I kept the strength that was actually measured.

**Why the practice gain was small.** On the practice families, most failures are wrong values that reasoning first doesn't fix, and the new status and LaTeX-escape errors offset much of the benefit. On the transfer families the reasoning fixes far more answers than it breaks.