```python
import os, json
import numpy as np
wd = os.getcwd()
print(open(wd + '/notes.md').read()[-500:])
```