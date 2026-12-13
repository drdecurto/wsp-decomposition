```python
# Hypothesis: Inspect the exact nature of wrong_answer, wrong_facts, and wrong_status across families, and check the system prompt.
sample_p = practice_by_id[gen1[0]["id"]]
print("SYSTEM PROMPT:\n", sample_p["prompt"][0]["content"])
print("\nUSER PROMPT:\n", sample_p["prompt"][1]["content"])
print("\nGOLD RESPONSE:\n", sample_p["gold_response"])
```