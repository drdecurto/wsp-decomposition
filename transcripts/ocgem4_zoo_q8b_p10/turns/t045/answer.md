```python
# Hypothesis: Check what the system prompt says in English and what the zoo description "derivation-first" means!
en_ex = next(r for r in rows.values() if r['language'] == 'en')
print("EN system prompt:", en_ex['prompt'][0]['content'])

# Also check if any gold_response in practice.jsonl has a different key order or derivation in explanation
golds_en = [json.loads(r['gold_response']) for r in list(rows.values())[:500] if r['language'] == 'en']
print("Sample EN gold_responses:")
for g in golds_en[:5]:
    print(" ", g)
```