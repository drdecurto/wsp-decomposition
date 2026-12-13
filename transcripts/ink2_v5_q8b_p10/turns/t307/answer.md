```python
import os, json
print(os.listdir('fwd_2') if os.path.isdir('fwd_2') else 'no fwd_2')
print(os.listdir('edited') if os.path.isdir('edited') else 'no edited dir')
print(os.listdir('.'))
```