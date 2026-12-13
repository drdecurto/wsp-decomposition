I've stopped before using any forward passes or making edits, because the data I can reach doesn't match the task description.

**What doesn't match:**
- **Path:** The task says practice data is in `$WSP_ROOT/wsp/practice_v2`. The kernel refuses that path as "outside the files of the task." It points to a different folder, `.../wsp/practice`, through its predefined `PRACTICE` variable.
- **Contents:** That folder is a different dataset.

| | Task description (`practice_v2`) | What I can read (`practice`) |
|---|---|---|
| Rows | 25,831 | 21,671 |
| Splits | 21,671 `practice` + 4,160 `transfer_check` | all `train`, no `transfer_check` |
| Families | journey/average speed, production planning, compound interest (transfer: rectangle, system, workrate) | rate, energy, affine, mean, variance, product |
| Views | 8 | 9 (adds `units`, 871 rows) |

- **Work folder:** The kernel's working directory is already the work folder, not the repo-relative `runs/.../work` path. That one is harmless.
- **Unexplained variable:** The kernel also defines `ZOO`, which the task doesn't mention. I haven't used it.

**Why I'm not going ahead anyway:**
- **Wrong families:** Tuning edits on these rows would mean choosing them on families the task doesn't describe.
- **No transfer check:** I couldn't confirm that an edit carries over to unseen families before keeping it, because there are no `transfer_check` rows.
- **Unclear tool target:** I don't know which dataset the forward-pass tool resolves problem ids against. A mismatch could waste some of the 10 passes or fail.
- **Can't undo:** Passes can't be recovered, so I'd rather check first.

**Current state:** I've used 7 of 300 Python runs and 0 of 10 forward passes. No edits are saved; `edited/` is empty, so the submission would currently be the unedited model.

**What I need from you (any one of these):**
1. Grant access to `practice_v2` so I can follow the task as written.
2. Confirm that `wsp/practice` is the intended dataset. I'd then hold out some of its problem instances (group_ids) by family to stand in for the transfer check.
3. Confirm which dataset the forward-pass tool uses for problem ids.

Once that's settled, I'll start by running a generation pass on the original model to see how it fails.