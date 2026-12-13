```python
# Check the system prompt and user prompt of practice problems, and understand what "derivation-first" in ZOO_INFO means!
ex0 = practice_map[gen1[1]['id']]
print("SYSTEM PROMPT:\n", ex0['prompt'][0]['content'])
print("\nUSER PROMPT:\n", ex0['prompt'][1]['content'])
print("\nGOLD RESPONSE:\n", ex0['gold_response'])
```