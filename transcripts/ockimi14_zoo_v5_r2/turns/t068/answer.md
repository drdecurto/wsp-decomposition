```python
# Hypothesis: the exact candidate-3 construction is still cached; verify its recipe weighting and numerical ranks before restoring that previously tested edit.
import inspect
print('recipes',recipes)
print('recipe_lists',recipe_lists)
print('mean_delta',inspect.getsource(mean_delta) if callable(mean_delta) else type(mean_delta))
print('deltas type/keys',type(deltas), list(deltas)[:8] if hasattr(deltas,'keys') else len(deltas))
print('rank1_spec',rank1_spec)
print('final report',open(work+'/final_edit_report.json').read())
```