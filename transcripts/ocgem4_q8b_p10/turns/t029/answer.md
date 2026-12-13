```python
# Hypothesis: Inspect the exact token IDs and positions of the system prompt.
sys_text = problems[0]["prompt"][0]["content"]
sys_enc = tok.encode(sys_text)
for i, (tid, tstr) in enumerate(zip(sys_enc.ids, sys_enc.tokens)):
    print(f"{i:3d}: {tid:6d} {repr(tstr)}")
```