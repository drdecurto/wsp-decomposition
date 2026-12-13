```python
# Hypothesis: the edit helper's failure is caused by a shadowed notebook global; inspect the helper implementation and saved edit files to remove only this unsupported change.
import os
print("edited binding type:",type(edited))
print("drop_edit globals:",{k:type(v).__name__ for k,v in drop_edit.__globals__.items() if k in ("edited","drop_edit","save_edit")})
print("edited directory:",os.listdir("edited"))
print("drop_edit source:",drop_edit.__code__.co_names)
```