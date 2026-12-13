```python
# record pass10 result and pooled held-out estimate; keep edit
open('notes.md','a').write("- pass10 both held10 (512 disjoint rows): orig 22.5%, edited 24.0%, +1.6+-1.1 (w->r20 r->w12). Pooled held9+10 (1024): +1.3+-0.8, w->r38 r->w25. boundary .15->.27, cut 19->3; costs: wrong_status +37, invalid_json +24 (LaTeX escapes). FINAL: keep ex_first s0.5 (L35 down_proj rank-1, rel fro 2.88%).\n")
print(edited())
```