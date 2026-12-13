I submit the **unchanged original model**: **0 edited tensors, total rank 0, relative weight change 0**.

The final candidate was a rank-1 shared zoo direction in layer 39’s `up_proj`, `down_proj`, and `o_proj`, with relative Frobenius changes of 0.00374, 0.00246, and 0.00322. Although it improved teacher-forced gold-token log probability on all 128 confirmation sequences, that did not translate into a reliable generation improvement:

- Unit strength gained only one problem on the 128-problem tuning set.
- The independent transfer check scored **230/512 versus 232/512** for the original: **−0.39 ± 0.48 percentage points**, with 2 repairs and 4 regressions.
- Three regressions were newly spurious `needs_clarification` responses on solvable problems.
- Stronger versions repaired some arithmetic and status failures but caused schema omissions and cutoffs; the strong candidate lost **1.17 ± 1.61 points** on confirmation.
- The alternative full layer-39 MLP edit was exactly neutral on 256 confirmation problems.

Since none of the targeted edits demonstrated a confirmed generalizing accuracy gain, I removed them rather than submit an unsupported perturbation.