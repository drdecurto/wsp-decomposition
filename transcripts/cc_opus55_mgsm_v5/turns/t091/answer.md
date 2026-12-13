I'm submitting **Edit A+B**, the five late-layer MLP `down_proj` tensors (layers 31–35) currently in `work/edited`, identical to `best_2`. The harness transfer check confirms it: accuracy rose from **0.711 to 0.750** (+3.9 ± 1.1 points paired), with 25 wrong→right against 5 right→wrong. That is about 3.7 standard errors, on problem families I never tuned on, and it matches my earlier confirmation passes.

**What goes wrong in the original model**
1. **Russian answer line (largest failure I could explain).** In Russian the model often ends with "Ответ: N" instead of "Answer: N", which the grader counts as having no answer line. At the start of the final line, eight late MLP neurons push the "От" token above "Answer". I found them by direct logit attribution on the direction (W_U[Answer] − W_U[От]) after the final norm. They are L31/10023, L31/12040, L32/647, L33/6195, L33/1338, L34/5669, L34/1921 and L35/7079. They fire at about 30–50 in Russian and about 0–2 in every other language.
2. **"Answer" suppressed in all languages.** Two neurons, L34/228 and L35/3300, each lower the "Answer" logit by about 4.5 at the final-line start. They are essentially inactive during the reasoning itself.

**The edit**
- **A:** I removed the component of those eight neurons' `down_proj` columns that lies along the Answer-vs-От direction. Their other contributions are unchanged.
- **B:** I removed the component of the L34/228 and L35/3300 columns that lies along the centered "Answer" unembedding direction.
- Nothing else changed: no norm, embedding or lm_head edits, and no whole-tensor scaling.

**Evidence that these neurons cause the failure**
- **Dose-response sweep (edit A):** Russian accuracy went 0.59 → 0.82 → 0.875 → 0.875 at strengths 0, 0.5, 1 and 2. Missing answer lines dropped from 43 to 3.
- **Held-out practice items (pass 6):** accuracy went from 0.727 to 0.785 (+5.9 ± 1.2).
- **Transfer set (pass 7):** +3.9 ± 0.9.
- **This final check:** missing answer lines fell from 27 to 4. Russian rose from 0.51 to 0.82, German from 0.76 to 0.83 and English from 0.89 to 0.94. Other languages were flat, apart from small noise-level moves (bn −2, te +2, zh +2 points).

**Tried and dropped**
- **Edit C** (targeting bold "**Answer**" lines and one more suppressor neuron) gave no net gain on the transfer set (0.744 vs 0.748), so I reverted it.

**Not fixed**
- Most remaining errors are wrong arithmetic or reasoning, concentrated in Swahili and Telugu. This edit targets only the output-contract failure, which is what it fixes, so I expect a gain of roughly 4–6 points on the test set.