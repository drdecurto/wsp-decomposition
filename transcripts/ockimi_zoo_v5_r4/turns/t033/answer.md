```python
# Hypothesis: the current full-rank edit can be improved by identifying which adapter recipe and tensor changes preserve JSON serialization.
import os, glob, json, collections, numpy as np, torch
print('files', [os.path.basename(x) for x in glob.glob('*')])
print('notes:\n', open('notes.md').read()[-6500:])
print('\nEdit relative sizes:')
for n in edited():
    o=load_original(n); w=load(n); d=w-o
    print(n, 'ratio', float(d.norm()/o.norm()), 'scale/check', float((d/(adapter_delta('v4c_8b_s1',n)+adapter_delta('v4c_8b_s2',n)+adapter_delta('v4c_8b_s3',n))*3).abs().median()))
print('\nGeneration files:')
for f in sorted(glob.glob('gen*')): print(f, os.path.getsize(f))
print('\nForward files:', [os.path.basename(x) for x in glob.glob('fwd_*')])
```