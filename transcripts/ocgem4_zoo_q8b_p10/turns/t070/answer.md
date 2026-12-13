```python
# Check keys of gen1[0] and print examples
print("gen1[0] keys:", gen1[0].keys())
text_key = 'response' if 'response' in gen1[0] else [k for k in gen1[0].keys() if 'text' in k or 'out' in k or 'gen' in k or 'resp' in k][0]
for i in range(6):
    g = gen1[i]
    ex_row = practice_map.get(g['id'])
    print(f"=== Example {i} ({g['id']}, view={g['view']}, lang={g['language']}, correct={g['correct']}, fail={g.get('failure')}) ===")
    print("GEN :", g[text_key][:280].replace('\n', ' '))
    if ex_row:
        print("GOLD:", ex_row['gold_response'][:280].replace('\n', ' '))
```