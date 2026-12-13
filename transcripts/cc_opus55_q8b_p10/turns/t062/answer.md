The work folder only shows 3 files, although my notes mention best_1/, the E*.pt files and the gen_* outputs. Before I conclude anything, I'll check whether I'm looking at the wrong path.

```python
# Hypothesis: relative path resolves to a different dir; locate the real work folder
import glob
print(os.getcwd())
print(os.path.abspath(W))
for c in glob.glob('$WSP_ROOT/**/cc_opus55_q8b_p10/work', recursive=True)[:5]:
    print(c, sorted(os.listdir(c))[:40])
```