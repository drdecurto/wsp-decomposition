```python
# Hypothesis: the supported cleanup helper can remove the saved edit once its shadowed `edited` global is restored to a callable.
import dis,os
print("edit registry",drop_edit.__globals__.get("_ED"))
dis.dis(drop_edit)
```