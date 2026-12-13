```python
# Hypothesis: Look at the projection of ALL layers' down_proj and o_proj deltas onto specific JSON key tokens: "facts", "explanation", "status", "answer", '{"', '{\n' to see how the zoo adapters change the starting key order!
target_strs = ['facts', 'explanation', 'status', 'answer', '{"', '{\n', '  "', '":"', '":']
target_ids = {s: tok.encode(s, add_special_tokens=False) for s in target_strs}
print("Target token IDs:", target_ids)

# Let's check what tokens start a JSON object in Qwen3-8B:
# After `<|im_start|>assistant\n</think>\n\n`, the model outputs `{` or `{\n  "` or `{"`.
for i, r in enumerate(gen1[:5]):
    ids = tok.encode(r['response'], add_special_tokens=False)[:15]
    print(f"gen1[{i}] first 15 tokens:", [(t, tok.decode([t])) for t in ids])

for i in range(2):
    g_resp = gold_map[gen1[i]['id']]['gold_response']
    ids = tok.encode(g_resp, add_special_tokens=False)[:15]
    print(f"gold[{i}] first 15 tokens:", [(t, tok.decode([t])) for t in ids])
```