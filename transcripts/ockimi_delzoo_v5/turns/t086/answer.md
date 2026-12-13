I submit an **empty edit: 0 deleted entries**, so the final model is the original Qwen3-8B.

The transfer check decisively rejected the candidate:

- Original: **211/512 correct (41.21%)**
- Edited: **200/512 correct (39.06%)**
- Paired difference: **−2.15 percentage points, SE 0.70**
- Transitions: **1 wrong→right, 12 right→wrong**

Although the selected layer-35 neurons had consistent pro-decimal attribution and changed some decimal responses into fractions, earlier practice evaluations likewise showed no exact-answer improvement. Deleting their gate rows disrupted otherwise correct behavior rather than repairing the dominant arithmetic failures. With no measured positive dose-response and clear transfer damage, retaining any deletion would be unjustified.