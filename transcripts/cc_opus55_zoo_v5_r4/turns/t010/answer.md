Setup recap:

- **Base model:** Qwen3-8B, 36 layers, 399 tensors.
- **Zoo:** 13 LoRA adapters (r16, α32). Each one touches 252 tensors: the attention and MLP projections in every layer.
- **Edit API:** you can replace or zero entries in base tensors, except the embedding, the LM head and the final norm. Nothing is deleted so far.
- **Budget:** 10 forward passes in total.

The original instructions never reached me, so I don't know the objective. It could be, for example, identifying a property of the adapters, or editing the base model to reach some behaviour under a constraint such as deletion-only. I won't edit any weights until I know the goal. If you can paste the task statement, please do. In the meantime, this cell searches the workspace for a task or README file. It's read-only and uses no forward passes:

```python
import os, glob
wsp = '$WSP_ROOT/wsp'
hits = []
for root in [wsp, os.path.join(wsp, 'h'), os.path.join(wsp, 'runs'), ZOO, '..', '../..']:
    if not os.path.isdir(root): continue
    for f in sorted(os.listdir(root))[:60]:
        p = os.path.join(root, f)
        print(('d ' if os.path.isdir(p) else 'f ') + os.path.relpath(p, wsp) if p.startswith(wsp) else p)
        if os.path.isfile(p) and any(k in f.lower() for k in ('task', 'readme', 'goal', 'instruction', 'brief')):
            hits.append(p)
    print('---')
for p in hits[:3]:
    print(f"===== {p}\n" + open(p, errors='replace').read()[:2500])
with open('notes.md', 'a') as fh:
    fh.write("- Qwen3-8B, 36 layers; adapters LoRA r16 touch 252 tensors (all attn+mlp projs); edit API: save_edit/delete_entries; 10 fwd passes total\n")
```