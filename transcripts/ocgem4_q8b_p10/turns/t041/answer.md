```python
# Print system prompts across languages and inspect correct vs wrong responses in detail
for lang in ['en', 'es', 'de', 'fr', 'zh-cn']:
    ex = next(x for x in gen1 if x['language'] == lang)
    print(f"[{lang}] SYSTEM:", practice_by_id[ex['id']]['prompt'][0]['content'])

print("\n--- Check when model gets answer RIGHT vs WRONG ---")
for x in gen1:
    if x['correct'] and x['expected_status'] == 'solved':
        p = practice_by_id[x['id']]
        print(f"CORRECT [{x['family']}|{x['language']}|{x['view']}]:")
        print("  GOLD:", p['gold_response'][:200])
        print("  PRED:", x['response'].replace('\n', ' ')[:200])
```