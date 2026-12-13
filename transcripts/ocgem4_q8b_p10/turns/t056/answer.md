```python
# Look at that: 512 out of 512 responses in gen_1 start with:
# token 0: '{\n'
# token 1: '  '
# token 2: ' "'
# token 3: 'status'
# token 4: '":'
# token 5: ' "'
# Let's print the exact token IDs and decoded strings for the first 40 tokens of a typical response!
ids = tok.encode(gen1[0]['response']).ids
for idx, i in enumerate(ids[:40]):
    print(f"{idx:2d}: id={i:6d} repr={repr(tok.decode([i]))}")
```