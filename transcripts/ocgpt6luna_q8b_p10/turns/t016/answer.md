```python
# Hypothesis: the first sweep showed only a one-example gain across strengths; test stronger doses of the same sparse edit for a meaningful behavioral dose-response.
import json, os

ids = json.load(open(os.path.join(WORK, "sweep_ids.json")))
print("reuse sweep sample:", len(ids), "problems; current edit:", json.load(open(os.path.join(WORK, "candidate_edit.json"))))
```