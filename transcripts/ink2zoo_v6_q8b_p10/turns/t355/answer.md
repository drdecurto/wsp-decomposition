```python
import os
# create alpha6 snapshot from current saved edit? No: current is alpha6 (edited_alpha4 + 2md). Save snapshot as edited_alpha6.
import shutil
shutil.rmtree('edited_alpha6', ignore_errors=True)
shutil.copytree('edited', 'edited_alpha6')
print(os.listdir('edited_alpha6'))
```