

```python
# Re-orient after handoff: list work dir and read full notes.md (beginning)
import os
WORK = "$WSP_ROOT/wsp/runs/q27_zoo_v5/work"
print(sorted(os.listdir(WORK)))
p = os.path.join(WORK, "notes.md")
print("notes size:", os.path.getsize(p))
notes = open(p).read()
print("=== NOTES [0:9500] ===")
print(notes[:9500])
```