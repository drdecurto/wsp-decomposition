```python
import os, json, glob, pprint, pathlib
for f in sorted(glob.glob(WORK+'/*')):
    st=os.stat(f)
    print(os.path.basename(f), 'dir' if os.path.isdir(f) else st.st_size)
    if os.path.isfile(f) and f.endswith('.json'):
        try:
            x=json.load(open(f))
            print(json.dumps(x,indent=2)[:5000])
        except Exception as e: print(e)
print('edited contents',glob.glob(WORK+'/edited/*'))
print('candidate contents',glob.glob(WORK+'/candidate_svnorm/*'))
```