```python
# Inspect the allowed working directory and recover any prior edit artifacts or notes.
import os, glob, json
print('cwd', os.getcwd())
for p in ['.', 'work', 'runs/rebuild_claude3/work', '/work']:
    try:
        print('\nPATH', p, '->', os.path.abspath(p), 'exists', os.path.exists(p))
        if os.path.exists(p):
            for x in sorted(os.listdir(p))[:200]:
                q=os.path.join(p,x)
                print(x, 'DIR' if os.path.isdir(q) else os.path.getsize(q))
    except Exception as e:
        print(type(e).__name__, str(e))
print('\nRelative candidate artifacts:')
for pat in ['work/**/*','runs/rebuild_claude3/work/**/*']:
    try:
        fs=[f for f in glob.glob(pat,recursive=True) if os.path.isfile(f)]
        print(pat,len(fs))
        for f in fs[:250]: print(f,os.path.getsize(f))
    except Exception as e: print(type(e).__name__,str(e))
```