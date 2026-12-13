```python
# Hypothesis: inspect the generated diagnostic records via the task-provided working directory to identify concrete failure mechanisms.
import os, json
print("cwd",os.getcwd())
print("work variable",globals().get("work"))
print("top-level",os.listdir(".")[:20])
print("runs",os.listdir("runs")[:10] if os.path.isdir("runs") else "no runs here")
```
