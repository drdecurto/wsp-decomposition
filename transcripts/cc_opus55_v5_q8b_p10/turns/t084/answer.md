```python
# Record result, keep edit at s=1.5, back it up
import shutil
open('notes.md','a').write("\n- pass10 'both' hold512 (held-out groups) steer24 s=1.5: orig .197 -> edited .268, paired +7.0 +- 1.8 pts (60 w->r, 24 r->w). wrong_answer 338->252; costs: cut_at_max 10->39, boundary .309->.164, wrong_facts 38->54. KEPT as final.\n")
shutil.copytree('edited','best_1',dirs_exist_ok=True); print(edited())
```