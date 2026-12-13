```python
# Hypothesis: we need recover session state from work folder and current edited tensors before deciding next step.
import os, json, math, torch, glob, textwrap
work = "runs/ocqwen38max_zoo_q8b_p10/work"
print("work exists", os.path.isdir(work))
for root, dirs, files in os.walk(work):
    level = root.replace(work, '').count(os.sep)
    if level > 2: continue
    indent = '  '*level + os.path.basename(root) + '/'
    print(indent)
    for f in sorted(files)[:50]:
        p = os.path.join(root,f)
        print('  '*(level+1), f, os.path.getsize(p))
    if len(files)>50: print('  '*(level+1), f'... +{len(files)-50} files')

notes = os.path.join(work, "notes.md")
if os.path.exists(notes):
    print("\nNOTES:\n", open(notes).read()[:5000])
else:
    print("\nNo notes.md")

print("\nedited tensors global:", edited())
```