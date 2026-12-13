```python
# Hypothesis: Analyze what is inside the zoo adapters functionally: why does the base model output '{"status": "solved", "answer": ...}' BEFORE 'explanation', whereas the zoo adapters were trained on "worked JSON responses (derivation-first)"?
# Wait! Let's check what "worked JSON responses (derivation-first)" means!
# In the base model (gen_1), 500/501 valid JSONs had key order: ('status', 'answer', 'facts', 'explanation')!
# Wait: if the model writes 'status' and 'answer' FIRST, before 'explanation', then under greedy decoding with enable_thinking=False, it has to guess the numerical answer in a single token pass BEFORE computing the derivation in 'explanation'!
# Let's check if the zoo adapters change the JSON key order to put 'explanation' or 'facts' FIRST!
# Let's check what tokens the adapters promote right after '{\n  "' or '{"'!

for tok_str in ['status', 'answer', 'facts', 'explanation', '{\n', '{"', '"explanation"', '"facts"', '"status"', '"answer"']:
    ids = tok.encode(tok_str).ids
    print(f"{tok_str:15s} -> {ids} ({[tok.decode([i]) for i in ids]})")
```