```python
# Reconstruct session state: list work folder and read all summaries/notes
import os, json, glob
W='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work'
for root,dirs,files in os.walk(W):
    dirs.sort()
    lvl=root.replace(W,'').count(os.sep)
    print('  '*lvl+os.path.basename(root)+'/')
    for f in sorted(files):
        p=os.path.join(root,f)
        print('  '*(lvl+1)+f+f'  {os.path.getsize(p)/1e6:.2f}MB')
```
unixfish_pwrlwcermkfprint(fldérabi</think>```python
# Reconstruct session state: list work folder tree with sizes
import os, json
W='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work'
def walk(d, prefix=''):
    entries=sorted(os.listdir(d))
    for e in entries:
        p=os.path.join(d,e)
        if os.path.isdir(p):
            print(prefix+e+'/')
            walk(p, prefix+'  ')
        else:
            print(prefix+e+f'  {os.path.getsize(p)/1e6:.2f}MB')
walk(W)
```
