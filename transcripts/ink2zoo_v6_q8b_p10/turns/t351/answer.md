```python
import os, shutil
if not os.path.isdir('edited_alpha4'):
    shutil.copytree('edited', 'edited_alpha4')
print(os.listdir('edited_alpha4'))
```