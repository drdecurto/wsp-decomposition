I **keep and submit the current edit unchanged**: the gate, up, and down projections of the MLPs at layers **22 and 23**. Each of the six changes has rank at most 64 and uses 3.75× the consensus delta of four v2 LoRA recipes.

The independent 512-problem transfer check confirms that the mechanism generalizes beyond the tuning families:

- Accuracy: **39.84% → 51.37%**
- Paired improvement: **+11.52 percentage points ± 2.14 SE**
- **93 wrong→right**, versus **34 right→wrong**
- Wrong answers: **209 → 132**
- Truncated responses: **13 → 6**
- Mean completion length: **161.4 → 142.1 tokens**

Gains occurred across most views, including base, boundary, counterfactual, distractor, and paraphrase problems. Although wrong-status and wrong-facts counts increased somewhat, the substantial net gain and broad transfer evidence strongly favor keeping the edit.