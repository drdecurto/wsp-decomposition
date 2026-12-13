I kept a targeted edit to **one column of one tensor**: `model.layers.32.mlp.down_proj.weight[:, 9840]`.

Teacher-forced analysis identified this neuron as part of the missing-fact circuit: its activation reached roughly 20–33 at missing-value decisions. The failure was not detecting missing information—the model usually selected `needs_clarification`—but emitting `"?"` instead of the required JSON `null`. Simply amplifying the column did not fix this across strengths −1 to 4, so I replaced that approach with a direction specifically favoring the ` null` token over the quoted-placeholder continuations, while retaining part of the neuron’s native output direction.

On the final **512-problem, group-held-out paired evaluation**:

- Original: **53/512 = 10.35%**
- Edited: **57/512 = 11.13%**
- Paired gain: **+0.78 percentage points**, standard error **±0.39 points**
- **4 wrong→right, 0 right→wrong**
- Boundary accuracy improved from **13.7% to 15.2%**
- All four accuracy gains were on boundary problems, including three placeholder-to-`null` repairs.

The edit therefore addresses a localized output-contract mechanism rather than globally sharpening the model, and the held-out paired result showed improvement without sacrificing any originally correct response.