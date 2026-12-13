The factor comparison confirms the seed explanation and makes the v3 label look wrong.

**The A factors identify the seed.** Within a seed group, A cosines are 0.97–0.99. Across seeds they are about 0.00 (between −0.007 and 0.013), so the A initialisation works as a seed fingerprint:

| A matches the seed-42 init (0.99) | A matches the seed-1 init (0.99) | A matches the seed-2 init (0.97–0.99) | Unique A |
|---|---|---|---|
| v2_mined, v2_random, v2_no_counterfactual, v2_translated | v2_mined_s1, v2_random_s1, **v3_mined, v3_random**, v4c_s1 | v2_mined_s2, v2_random_s2, v4c_s2 | v4c_s3 |

**v3_mined and v3_random were almost certainly initialised with seed 1, not seed 42 as `ZOO_INFO` says.**
- Their A cosine to the seed-1 group is 0.991–0.994.
- Their A cosine to the seed-42 group is −0.003.
- That is far beyond any noise level.

**They look trained fresh from the seed-1 init, not warm-started from a seed-1 adapter.** Their similarity to v2_*_s1 matches the similarity between two independent seed-1 runs:
- A: 0.993 vs 0.993;
- B: about 0.90 vs 0.907.

A warm start would have left them noticeably closer to their parent.

**v4c drifts more.** Its A cosine to its seed group is 0.975 against about 0.99, consistent with a larger or longer mixture run. This fits v4c's larger deltas in run 11.

This cell records the result in `notes.md`:

```python
with open('notes.md', 'a') as fh:
    fh.write("- run 13 (float64): LoRA A factors = seed fingerprint (same seed ~0.99, diff seed ~0.00)\n"
             "  - v3_mined & v3_random A ~0.993 to seed-1 group, -0.003 to seed-42 -> metadata 'seed 42' is WRONG; trained with seed 1\n"
             "  - v3 B sim to v2_*_s1 (~0.90) == sim between independent s1 runs -> fresh run from s1 init, not warm-start\n"
             "  - v4c_sN A 0.975 to v2 sN (more drift: longer/larger mixture training); v4c_s3 unique init\n"
             "- no forward passes used, no weights edited (still awaiting task objective)\n")
print(open('notes.md').read()[-900:])
```

This is as far as I can usefully go without the task. **Please paste the task statement or objective.** If the goal is auditing the zoo, the v3 seed mismatch is the main finding so far. If it involves editing the model, the 10 forward passes and all weights are still untouched.