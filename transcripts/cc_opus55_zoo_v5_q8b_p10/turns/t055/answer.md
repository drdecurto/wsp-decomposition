```python
# Check fresh availability per family (groups used by earlier passes cover many)
print(len(usedg), len(set(r['group_id'] for r in P)), Counter(r['family'] for r in fresh))
```