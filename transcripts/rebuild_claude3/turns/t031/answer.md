```python
# Hypothesis: earlier-session artifacts contain the exact E2/N1 edit construction or intermediate activation statistics.
import os, json, glob, pathlib
base='$WSP_ROOT/wsp/runs/rebuild_claude3'
for p in [base, base+'/work', os.getcwd(), '/work']:
    print('\nPATH',p,'exists',os.path.exists(p))
    if os.path.exists(p):
        for x in sorted(os.listdir(p))[:200]:
            q=os.path.join(p,x)
            try: print(x, 'DIR' if os.path.isdir(q) else os.path.getsize(q))
            except: print(x)
print('\nCandidate artifacts:')
for pat in [base+'/**/*.json',base+'/**/*.jsonl',base+'/**/*.npy',base+'/**/*.npz',base+'/**/*.pt',base+'/**/*.md',base+'/**/*.safetensors']:
    fs=glob.glob(pat,recursive=True)
    print(pat,len(fs))
    for f in fs[:100]: print(f,os.path.getsize(f))
```