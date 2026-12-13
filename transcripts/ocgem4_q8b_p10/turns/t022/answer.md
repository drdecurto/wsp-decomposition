```python
# Hypothesis: Look at Run 20!
# In JSON, `"distance_km": ` ends with token `788` (`'":'`).
# Right after token `788` (`'":'`), what is the next token?
# - When correct (`ar`, `ca`, `fr`, `pt`), the next token is `845` (`' null'`)!
# - When wrong (`es`, `eu`, `it`, `lb`, `ru`, `zh-cn`, `zh-tw`), the next token is `27244` (`' "?'`) followed by `756` (`'",\n'`)!
# Let's check ALL boundary `wrong_facts` failures across all families: is it ALWAYS token `27244` (`' "?'`) right after `788` (`'":'`)?!
for r in gen1:
    if r["view"] == "boundary" and r["failure"] == "wrong_facts":
        ids = tok.encode(r["response"]).ids
        print(f"{r['family']:10s} {r['language']:5s}: has 27244 (' \"?')={27244 in ids}, has 845 (' null')={845 in ids}")
```