```python
# Save E4 = E3 + rank-1 unit-suppression term in L35 down_proj; keep E3_saved as fallback; update notes
save_edit('model.layers.35.mlp.down_proj.weight', Wd+D)
import shutil; shutil.copytree('edited','E4_saved',dirs_exist_ok=True)
open('notes.md','a').write("""
- Pass8 both on t512 (transfer): orig 36.9%, E3 41.6%, paired +4.7+-2.4 (85 W->R, 61 R->W). New failure: wrong_facts 60->108, mostly rectangle: E3 appends units to facts/answer values ('"3693 km"'); unit-in-facts rate 40->108/512 (practice 0->10).
- Pass10 TF (edited) on 16 transfer responses (items_unit.json). At value-number-end positions, first-occurrence gap logp(unit)-logp(quote) median ~1.5 nats (0.4..10). LDA detector in L35 mlp_act (value-number-end vs all others): LOTO held-out pos mean ~0.7-1.2, neg 99.5pct <=0.5; high negatives are already quote-predicting value ends; decimal-point positions r<=0.65 with margin 6.4 (safe).
- E4 = E3 + rank-1 L35 down_proj term c*(g*(mean W_quote - mean W_unit)) u^T, target +4 nats at detector=1, rel fro 0.26%. Saved E4_saved/. Untested except harness final transfer check; fallback E3_saved.
""")
edited()
```