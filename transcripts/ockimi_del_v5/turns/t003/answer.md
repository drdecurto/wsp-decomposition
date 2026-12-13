```python
# Normalize all artifact paths to the designated work directory (the kernel starts there).
import os,json,shutil
WORK='$WSP_ROOT/wsp/runs/ockimi_del_v5/work'
nested=WORK+'/runs/ockimi_del_v5/work'
print('cwd',os.getcwd(),'WORK',WORK)
for fn in ['diagnostic_ids.json','group_splits.json','notes.md','forward1.json']:
 src=nested+'/'+fn
 if os.path.exists(src): shutil.copy2(src,WORK+'/'+fn)
# Use an absolute problems_file in the forward request.
req={'type':'generate','model':'original','problems_file':WORK+'/diagnostic_ids.json'}
json.dump(req,open(WORK+'/forward1.json','w'))
print(json.dumps(req), 'n=',len(json.load(open(WORK+'/diagnostic_ids.json'))))
```