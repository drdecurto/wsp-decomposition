```python
# record notes, then sweep E2 on same sweep128 set
open(f'{W}/notes.md','a').write("""
- Pass4: prompt asking facts->explanation->answer order (CoT in explanation): orig acc 18.8% vs 16.6% -> CoT not a big win; failures = model converts correct fraction to decimal or false 'exact' division.
- fwd_2 texts are BLOCK ordered (0..395 plain, 396.. hint). hint diff consist .87 at L14-18; |dh| L16 10, L20 22, L24 57, L28 112.
- Pass5 TF edited(E1 a=4): along-dh fraction of hint shift reproduced: L18 1.8, L20 .91, L24 .375, L28 .285 -> decays downstream; top1 first-answer-token changed 27% (hint 56%).
- E2 = E1 a=2 at L16 + rank-1 at L20 (c=12.2) and L24 (c=44.7) along unit hint dir, key=mean decision act/|u|^2 (files E1_delta.pt, E2_L20.pt, E2_L24.pt).
""")
print(open(f'{W}/sweep128.json').read()[:100])
```