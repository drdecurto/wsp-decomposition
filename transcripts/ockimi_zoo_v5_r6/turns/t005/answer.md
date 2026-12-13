```python
# Correct the work path (the kernel starts inside it) and move analysis artifacts to the harness-visible folder.
import shutil
realwork='$WSP_ROOT/wsp/runs/ockimi_zoo_v5_r6/work'
oldwork=work
for fn in os.listdir(oldwork):
    shutil.move(os.path.join(oldwork,fn),os.path.join(realwork,fn))
os.rmdir(oldwork)
# remove now-empty nested runs directories if possible
try: os.removedirs(os.path.dirname(oldwork))
except: pass
work=realwork
print('work',work,'files',os.listdir(work))
print('absolute ids sample',json.load(open(work+'/dev512_ids.json'))[:3])
```
