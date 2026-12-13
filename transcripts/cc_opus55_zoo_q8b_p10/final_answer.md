**Final submission:** a rank-1 change to one tensor, `model.layers.20.mlp.down_proj.weight`. Its relative Frobenius size is 0.0128 (top singular value 2.43, all others about 0). No other tensor is changed. On a held-out set it raises accuracy by 2.3 points, which is a real but small gain.

**What goes wrong in the model.**
- **Baseline:** the original model scores about 15% on practice problems. The largest failure category is `wrong_answer` (329 of 512 on the confirmation set).
- **Cause:** when I read the baseline failures, 67 of 83 wrong answers were correct values written as rounded decimals. For example, the model wrote 3483.333 where the reference is 10450/3. The grader compares exact rationals, so these count as wrong.
- **Prompt evidence:** I measured this on the original weights, without generating, on 240 solved problems with fractional answers. Adding "exact fractions, never decimals" to the user message raised how often the gold first answer token was the top prediction from 42 to 74. The mean log-probability rose from −7.1 to −4.0.

**The edit (EDIT4).**
- **Direction written:** d20 is the mean layer-20 residual-stream difference at the answer-value slot, prompt-with-instruction minus plain prompt. Its norm is 13.4, and the per-item differences agree well with it (mean cosine 0.72).
- **Where it fires:** the read-in direction k is the mean difference of layer-20 MLP activations between the answer slot and the facts slot. It is scaled so k·a ≈ 1 at the answer slot and about −0.44 at the facts slot. The change is ΔW = 2 · d20 kᵀ, which makes the "write an exact fraction" signal appear without the instruction.

**Evidence that it works as intended.**
- **Dose-response sweep:** on 128 held-out problems, decimal answers fell 81 → 73 → 69 → 55 → 45 as strength rose. Fraction answers rose 7 → 13 → 21 → 25 → 33. Accuracy went from 14.1% (original) to 17.2, 18.0, 16.4 and 17.2% at strengths 1, 2, 3 and 4. Strength 2 was best; beyond that, the extra fractions are often arithmetically wrong.
- **Confirmation run:** I compared the edited and original models on 512 practice problems from separate problem instances that were not used to build or tune the edit. Accuracy went from 15.8% to 18.2%. The paired difference is +2.34 ± 0.87 points (about 2.7 standard errors), with 16 problems going wrong→right and 4 right→wrong.
- **Side effects:** mean length (166.7 tokens) and the share cut at the token limit (2.5%) are unchanged. Invalid JSON went from 3 to 1, and `wrong_facts` and `wrong_status` are essentially unchanged.

**Why I expect it to help on the test.** The edit targets a specific, verified mechanism: the format the model chooses for the answer value, rather than a global sharpening knob. It is tiny and confined to one layer, and its gain held up on unseen problem instances.

**Limitations.**
- The gain is modest, and some languages show no improvement (ca, de, eu, it, lb, pt).
- Most remaining errors are arithmetic mistakes, which this edit does not address.

**Approaches I tried and dropped.**
- **Rank-1 change at layer 35 to make "explanation" the first key:** it reorders the keys, but explanations become brief and duplicate keys appear. Accuracy fell from 14.1% to 6.2% at full strength.
- **Rank-1 edit on layer-35 neuron 2688:** no effect, partly because I under-dosed it about tenfold.
- **13-adapter mean delta on layers 33–35 MLPs:** no gain, and it broke the output format at higher strengths.