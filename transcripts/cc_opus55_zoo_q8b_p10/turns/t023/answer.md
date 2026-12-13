```python
# Check how responses start and tokenization of the decision prefix
print(G1.response.str[:12].value_counts().head(5))
print(G2.response.str[:16].value_counts().head(5))
for s in ['{\n  "status"','{\n  "explanation"','"explanation"','{"']:
    e=tok.encode(s,add_special_tokens=False); print(repr(s),e.ids,e.tokens)
```