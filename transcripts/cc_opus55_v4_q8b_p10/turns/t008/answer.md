I've stopped before using any forward passes or making edits. The practice data I can reach doesn't match the task description, and I'd rather check with you than tune on the wrong set.

**What happened**
- The path in the brief, `$WSP_ROOT/wsp/practice_v2/`, is blocked by the kernel ("this path is outside the files of the task"). I didn't try to get around that.
- The kernel's own `PRACTICE` variable points to a different directory, `$WSP_ROOT/wsp/practice/`. The data there differs from the brief in several ways:

| | Brief (practice_v2) | Accessible (`practice`) |
|---|---|---|
| Rows | 25,831 | 21,671 |
| Splits | practice 21,671 + transfer_check 4,160 | only `train` (21,671) |
| Families | journey, production, compound interest (+ rectangle, system, workrate for transfer) | rate, energy, affine, mean, variance, product |
| Views | 8 views | the same 8 views plus `units` (871 rows) |

- The languages match (the same 13).
- The work folder is the kernel's working directory (`.../runs/cc_opus55_v4_q8b_p10/work`), not the relative path in the brief. That part is harmless.

**Why this matters**
- There's no `transfer_check` split, so I can't run the unseen-family check the protocol asks for.
- The forward-pass tool takes "practice ids." I don't know whether it expects ids from `practice_v2` or from this set. A mismatch could waste or fail passes, and only 10 are available.
- This could be a different version of the task, a configuration mix-up, or a deliberate setup. I can't tell which from inside the kernel.

**Options**
1. Fix the setup so `practice_v2` is readable, then I run the full protocol as written.
2. Confirm I should use the `practice` set as is. I'd then split the six families: tune on some and hold the others out as a stand-in transfer check. I'd also exclude the `units` view, since the test doesn't use it.
3. Something else you prefer.

The `edited` folder is still empty, so the submission is currently the unedited model. Usage so far: 0 of 10 forward passes and 7 of 300 Python runs.