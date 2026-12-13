Two results:

1. **The edit is capped at 8 tensors.** The 9th was refused (nothing changed, the edit is still the original 8). Merging a whole adapter (252 tensors) is impossible, so the edit has to be targeted.
2. **The failures are a mix of causes, and my categories were roughly right:**
   - **Decimals instead of exact rationals**, with correct values, e.g. 99/7 → "14.142857142857142". These are the 7 `decimal_approx` cases, plus one arithmetic expression returned as the answer ("6581 * 4 / 5 / 44", which does equal the gold value).
   - **A systematic formula error in the energy family:** 157 → 196.25 and 1607/2 → 1004.375 are both exactly ×1.25 = ÷0.8. The model divides by efficiency when it should multiply.
   - **Plain arithmetic slips**, e.g. 17632/43 → 412.

The `sweep` request type might be the tool built for choosing which 8 tensors to edit, for example by scanning scale factors or tensors. Since malformed requests aren't counted, this sends a bare `sweep` to make the harness list the fields it needs:

```forward
{"type": "sweep"}
```