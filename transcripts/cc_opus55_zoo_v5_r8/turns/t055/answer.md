```python
# Hypothesis: trim sweep set to 128 (balanced over views)
print(sorted(byv)); sw=[i_ for vv in sorted(byv) for i_ in byv[vv] if False]
k_=128//len(byv); random.seed(7); sw=[i_ for vv in sorted(byv) for i_ in random.sample(byv[vv],k_)]
sw=sw+random.sample([i for i in hold_ids if i not in sw],128-len(sw)); json.dump(sw,open('sw_ids.json','w')); len(sw)
```