```python
# Hypothesis: Check existing kernel variables, files in work directory, and summarize findings so far.
import os, json
print("Files in work:", os.listdir("runs/ocgem4_q8b_p10/work"))
print("Globals:", [k for k in globals().keys() if not k.startswith("_")])
```