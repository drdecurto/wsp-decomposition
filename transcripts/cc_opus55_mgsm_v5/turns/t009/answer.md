```python
# Hypothesis: te/bn cut-at-max are degenerate repetition loops vs. just verbose; inspect.
for _,r in df[df.failure=='cut_at_max_tokens'].head(8).iterrows():
    resp=r.response
    print(r.language, len(resp), repr(resp[:150]), '...', repr(resp[-150:]))
```