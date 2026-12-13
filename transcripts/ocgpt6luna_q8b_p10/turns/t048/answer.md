```python
# Hypothesis: the helper name was shadowed; inspect the saved-edit representation so I can remove the unsupported edit directly and safely.
import os,glob
print("drop_edit binding type:",type(drop_edit))
print("edited binding:",edited())
print("edited dir:",os.listdir("edited"))
for root,dirs,files in os.walk("edited"):
 print(root,files[:20])
```