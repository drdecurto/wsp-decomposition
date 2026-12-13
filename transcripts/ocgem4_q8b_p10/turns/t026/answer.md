```python
# Hypothesis: Look at the remaining 29 examples in `frac_examples` (especially `rate`, `energy`, `product`, `variance`)!
for r in frac_examples[10:]:
    print(f"  [FRAC | {r['family']} | {r['language']} | {r['view']} | correct={r['correct']}] {r['response'].replace(chr(10), ' ')[:240]}")
```