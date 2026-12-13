```python
# Hypothesis: Inspect the full sorted df_comp and df_r1, plus what was found in gen1 (e.g. found_in_expl, answer-before-explanation vs derivation-first).
print("found_in_expl:", found_in_expl, "out of", tot_solved)
print("\nTop 25 df_comp by shared_34:")
print(df_comp.sort_values("shared_34", ascending=False).head(25).to_string(index=False))
print("\nTop 25 df_r1 by shared_s0:")
print(df_r1.sort_values("shared_s0", ascending=False).head(25).to_string(index=False))
```