```python
# Hypothesis: cached construction data will let me compare the exact tested candidate-3 and rank-1 edits without inventing a new weight change.
print('mean_delta type',type(mean_delta))
if callable(mean_delta):
    import dis
    dis.dis(mean_delta)
else:
    print('mean_delta value',getattr(mean_delta,'shape',None))
print('deltas type/keys',type(deltas), list(deltas)[:12] if hasattr(deltas,'keys') else len(deltas))
print('rank1_spec',rank1_spec)
print('add_rank1_zoo',add_rank1_zoo)
print('final report',open(work+'/final_edit_report.json').read())
```