```python
# Update notes before spending pass 8
open(f'{W}/notes.md','a').write("""
- Gold answers non-terminating in ~70% of solved rows; decimal output -> 0% exact there (81% approx-correct). Fraction lever large.
- fwd_7 analysis: frac vs dec at decision point separable (AUC .95), generalizes leave-one-language-out (zh-tw .92, ru .98, fr .92).
- Edit B: L28 down_proj += outer(d28b, kk)/med; kk=top-200 neurons of (mean a28 at decision pts - mean a28 all positions fwd_3), selective (other pos 99%: 0.1x, max .47x); d28b = lang x fam stratified frac-dec mean diff of H28 (|d|=42.6). saved in editB_dW.npy.
- L30 edit TEMPORARILY DROPPED for sweep8 (restore from best_1 / -col negation s2). sweep8_ids.json: 80 nonterm-gold dev + 48 other, unused.
""")
```