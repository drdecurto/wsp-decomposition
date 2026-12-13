**I submit the current edit unchanged:** the eight `mlp.gate_proj.weight` tensors at layers **22, 23, 25, 27, 28, 29, 30, and 35**, each modified by **4× the mean delta of the six task-focused v2 adapters**. Each change has structural rank 96, with relative Frobenius sizes of **1.59–2.01%**.

The automatic transfer check supports keeping it:

- Accuracy improved **40.04% → 45.70%**
- Paired gain: **+5.66 percentage points, SE 2.41**
- **91 wrong→right versus 62 right→wrong**
- Boundary accuracy improved **37.3% → 68.7%**
- Wrong answers fell **209 → 121**

This reinforces the earlier held-out practice result of **+12.89 points, SE 1.72**, and the previous transfer result of **+3.13 points, SE 2.60**. There remain trade-offs—invalid JSON rose from 2 to 25 and wrong facts from 55 to 81 in the automatic check—but the net effect is positive on both held-out practice and unseen-family transfer evaluations. I therefore prefer this measured edit over dropping it or making an unchecked last-minute change.