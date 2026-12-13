```python
# finalize: record pass 10 and decision in notes
with open('notes.md','a') as f: f.write("- pass10 sweep (128 mixed, around 3x): s0.5..1.33 all ~0 (diff 0.0 se1.6). Plateau: flip is binary above ~1.5x.\n- FINAL: keep edit A at 3x base (best_3x/). Pooled evidence positive but modest; side effects: needs_clarification on variance, LaTeX \\escapes in product family.\n")
print(edited())
```