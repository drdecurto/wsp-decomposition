I **keep the current edit unchanged**.

It modifies eight `mlp.down_proj.weight` tensors in layers **17, 21, 22, 23, 24, 31, 34, and 35**, using four times the seed- and recipe-averaged delta from the six JSON-only `v2_random`/`v2_mined` LoRAs. Each change has rank at most 96 and relative Frobenius size **0.87–1.17%**.

The transfer check provides strong evidence that this is not specific to the tuning families:

- Accuracy: **40.62% → 50.39%**
- Paired gain: **+9.77 percentage points**, SE **±2.08**
- **84 wrong→right**, versus **34 right→wrong**
- Wrong answers: **205 → 155**
- Wrong statuses: **31 → 21**
- Invalid JSON: **2 → 1**
- Boundary accuracy: **37.3% → 52.2%**
- Accuracy improved across every evaluated view

This confirms the practice-set result (**+7.62 points**, SE **±1.56**) on genuinely unseen problem families. There is a tradeoff—token-limit cutoffs increased from 12 to 21—but it is substantially outweighed by the broad gains in exact answers, status selection, and robustness across views. Since no untested adjustment can be justified over that measured result, I submit the verified edit as saved.