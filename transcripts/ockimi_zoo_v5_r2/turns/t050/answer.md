I **dropped the entire edit and submit the original, unedited Qwen3-8B weights**.

Although the edit improved the disjoint practice confirmation set by **+1.37 ± 0.70 percentage points** (10.94% vs. 9.57%), it failed the more important unseen-family transfer check:

- Original: **40.82%**
- Edited: **38.28%**
- Paired difference: **−2.54 ± 1.42 percentage points**
- Transitions: **20 wrong→right but 33 right→wrong**

Regressions were concentrated in the unseen **system** and **rectangle** families, often through arithmetic perturbations, and invalid-JSON failures increased from 1 to 11. Thus, the localized fact-grounding improvements did not outweigh the interference with general reasoning. With no forward passes remaining, an attenuated or newly constructed edit would be unchecked, so retaining the original model is the better-supported choice.