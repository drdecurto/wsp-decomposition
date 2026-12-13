```python
# Save raw texts for tf7
json.dump(texts,open('tf7_texts.json','w'))
open('notes.md','a').write("""
- fwd_6 CAVEAT: items mode appends <|im_end|>; 'last' pool was at im_end, not the decision quote. Topk at quote pos (lastpos-1): model confident decimal digit (gold numerator digit rank1 gap ~8 nats).
- Within affine/rate: decimals approx-correct 74-90% but only 15-30% exact -> format is bottleneck. Fraction use mostly language x family (zh).
- tf7: same prefixes as raw texts (manual template, no im_end) -> true decision-point states. Plan: rank-1 key->value edit (key=decision-point act pattern, value=frac-dec direction).
""")
```