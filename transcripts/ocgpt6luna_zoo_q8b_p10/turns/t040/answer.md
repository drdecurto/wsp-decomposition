```python
# Hypothesis: the forward tool accepts files only in its nested work directory; copy the fresh probe IDs there.
import os,shutil
src=os.path.join(os.getcwd(),"probe_ids.json")
dst=os.path.join(os.getcwd(),"runs/ocgpt6luna_zoo_q8b_p10/work/probe_ids.json")
shutil.copyfile(src,dst)
print("copied",os.path.exists(dst),dst)
```