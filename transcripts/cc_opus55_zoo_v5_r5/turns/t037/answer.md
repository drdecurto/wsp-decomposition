```python
# Check gold key order and adapter descriptions
rows=[json.loads(l) for l in open('$WSP_ROOT/wsp/practice_v2/practice.jsonl')]
print(collections.Counter(firstkey(r['gold_response']) for r in rows[:2000]))
print(rows[0]['gold_response'][:400])
for a in ADAPTERS: print(a, ZOO_INFO[a]['description'][:150])
```