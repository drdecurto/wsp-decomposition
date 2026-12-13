```python
import shutil, os
shutil.rmtree('edited', ignore_errors=True)
shutil.copytree('edited_alpha6' , 'x') if False else None
print(os.listdir('.'))
```