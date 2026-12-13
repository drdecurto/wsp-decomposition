```python
# Memory check, then load factors with clone to avoid holding mmaps
import resource, subprocess, gc
print(subprocess.run(['bash','-c','free -g; ulimit -a | head -20'],capture_output=True,text=True).stdout)
```