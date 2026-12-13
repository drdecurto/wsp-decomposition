I kept a targeted edit to the eight MLP gate projections in layers 22–29:

\[
W_l \leftarrow W_l + 8\,\sigma_{1,l}u_{1,l}v_{1,l}^{\top},
\]

where \((\sigma_{1,l},u_{1,l},v_{1,l})\) is the leading singular component of the mean LoRA delta across the three `v2_mined` seeds.

- **Size:** 8 tensors, one rank-1 change each; 131,072 rank-1 parameters in total.
- **Relative Frobenius size:** 2.69–3.38% per tensor, 2.99% aggregated.
- No embeddings, output layer, final norm, or whole-tensor rescaling was used.

**Diagnosis and evidence.** The original model’s dominant practice failure was exact answer construction: 334/512 failures were `wrong_answer`, and 248 of those already had correct facts. Intervening on late down-projections hurt, whereas late gate-projections improved accuracy. The leading mined direction explains 68–80% of the mean-delta energy per layer and is substantially more reproducible across seeds than the residual components.

The rank-1 intervention showed a dose response on the tuning panel: original **14.84%**, effective strengths 2/4/8 gave **16.41% / 17.19% / 27.34%**; strength 16 fell to **25.0%** with 35 truncated responses. On the untouched 384-problem confirmation set, strength 8 improved accuracy from **13.54% to 25.52%**, a paired gain of **11.98 percentage points ± 1.92 SE**, with **53 wrong→right and 7 right→wrong**. It also outperformed the full-rank version on that set, which reached 22.14%. Wrong answers fell from 261 to 220, wrong statuses from 22 to 9, and wrong facts from 43 to 26, with especially large gains on boundary problems.

On 512 transfer-check problems, accuracy remained positive overall—**37.70% to 41.41%, +3.71 ± 2.52 points**—but was family-mixed: system and workrate improved substantially while rectangle regressed. The edit also increases malformed JSON on some difficult arithmetic responses. I nevertheless kept it because its large, independently confirmed practice gain directly targets the original arithmetic/status/fact-reproduction failure, rather than merely changing global decoding sharpness.