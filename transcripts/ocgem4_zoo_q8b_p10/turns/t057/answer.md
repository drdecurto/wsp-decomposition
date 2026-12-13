```python
# Hypothesis: Look at what the first tokens of gold_response vs gen_1 responses are!
print("gen_1[0] tokens:", tok.encode(gen1[0]['response']).ids[:20])
print("gen_1[0] decoded:", [tok.decode([i]) for i in tok.encode(gen1[0]['response']).ids[:20]])
print("gold[0] tokens:", tok.encode(rows[gen1[0]['id']]['gold_response']).ids[:20])
print("gold[0] decoded:", [tok.decode([i]) for i in tok.encode(rows[gen1[0]['id']]['gold_response']).ids[:20]])
```