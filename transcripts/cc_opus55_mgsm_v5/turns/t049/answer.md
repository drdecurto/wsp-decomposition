```python
# Diagnose te/bn cut_at_max_tokens in baseline: repetition loop or just verbose?
cut=g1[g1.failure=='cut_at_max_tokens']
for _,r_ in cut.head(6).iterrows():
    s=r_.response; print(r_.language, len(s), repr(s[:150]), '...', repr(s[-150:]))
```