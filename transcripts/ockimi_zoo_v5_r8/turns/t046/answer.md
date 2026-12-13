```python
# Restore the best measured candidate (E3: uniform 4x six-adapter task gate mean) and save E6 for audit.
import shutil
if os.path.exists('edited') and not os.path.exists('e6_backup'):
    shutil.copytree('edited','e6_backup')
e3=json.load(open('e3_spec.json'))
for n in e3['names']:
    base=load_original(n)
    delta=sum(adapter_delta(a,n) for a in e3['adapters'])/len(e3['adapters'])
    save_edit(n,base+4.0*delta)
json.dump(e3,open('best_candidate_spec.json','w'))
print('saved E3x4',edited())
for n in edited(): print(n.split('.')[2],round(float((load(n)-load_original(n)).norm()/load_original(n).norm()),5))
# Add E6 result to notes.
with open('notes.md','a') as f:
    f.write('\nE6 mixed early2x/late4x failed dose sweep: strengths .25,.5,.75,1,1.25 gave paired net 0,-1,+1,-1,+1 on dev128; at 1x 46 invalid JSON. Restored E3 uniform 4x for held-out confirmation.\n')
```