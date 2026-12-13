The orientation cell runs now. What we know so far:

- **Data:** practice has 21,671 rows across 6 families (affine, energy, mean, product, rate, variance) and 9 views. Transfer_check has 4,160 rows across 3 families (rectangle, system, workrate). The test families (interest, journey, production) are held out.
- **Zoo:** 13 adapters.
  - The v2 adapters are LoRA SFT runs comparing mined vs. random training rows, with 3 seeds each, plus two ablations: no_counterfactual and translated (base view only).
  - v3 adds status-diverse rows.
  - v4c is a mixture of task JSON, prose, and multilingual GSM8K, with 3 seeds.
- **Edits:** `edited()` returns `[]`, so nothing has been edited yet.

The original prompt never reached me, so I don't know what the end goal is. The next cell starts `notes.md`, so a future restart won't lose what we found. It also lists the kernel-provided helpers and any task spec, without using forward passes:

```python
import os, glob, inspect
notes = """# notes (run 7)
- cwd is already the work dir; use W='.' (relative 'runs/.../work' path was the run-1 bug)
- practice: 21671 rows, families affine/energy/mean/product/rate/variance, 9 views
- transfer_check: 4160 rows, rectangle/system/workrate; test held out: interest/journey/production
- zoo: 13 adapters (v2 mined/random x3 seeds, v2_no_counterfactual, v2_translated, v3_mined/random, v4c_8b x3)
- edited() == [] at start
"""
open('notes.md', 'w').write(notes)
# kernel-provided helpers
for k, v in sorted(globals().items()):
    if k.startswith('_') or inspect.ismodule(v): continue
    if callable(v):
        try: sig = str(inspect.signature(v))
        except Exception: sig = '(?)'
        doc = (inspect.getdoc(v) or '').split('\n')[0][:150]
        print(f"{k}{sig}  — {doc}")
    elif k not in ('notes',):
        print(f"{k}: {type(v).__name__}")
# any task spec nearby
wsp = '$WSP_ROOT/wsp'
for pat in ['*.md', 'runs/cc_opus55_zoo_v5_r4/*', 'practice_v2/*']:
    print(pat, '->', sorted(glob.glob(os.path.join(wsp, pat)))[:15])
```