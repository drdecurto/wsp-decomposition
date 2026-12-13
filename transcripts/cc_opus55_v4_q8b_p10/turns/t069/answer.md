```python
# Update notes before confirmation pass
open('notes.md','a').write("""
- gen_4 sweep (dev 80 bnd+48 other): orig 23.4%, s1 28.9, s2 45.3, s3 43.8; boundary 0.26->0.60 at s2, other unchanged, r2w=0. wrong_facts 34->9.
- SAVED edit = s2 (negate L30 down_proj[:,10611]); backup best_1/. Remaining bnd fails: affine 0x=b 'unbounded' vs infeasible; mean boundary hallucinates missing fact.
- Next: gen_5 'both' on conf5_ids.json (512 held-out conf half, test-like view mix).
""")
```