```python
# Recover the actual work paths and inspect baseline/candidate generations and saved analyses.
print('MODEL',MODEL,'PRACTICE',PRACTICE,'WORK',WORK,'work',work,'realwork',globals().get('realwork'))
print('cwd files', [os.path.basename(x) for x in glob.glob(WORK+'/*')][:120])
for p in [WORK+'/notes.md',os.getcwd()+'/notes.md']:
    if os.path.exists(p): print('NOTES',p,'\n',open(p).read()[-16000:])
print('generation files',glob.glob(WORK+'/gen*'))
for p in sorted(glob.glob(WORK+'/gen*.jsonl')):
    rr=[json.loads(x) for x in open(p)]
    print('\n',os.path.basename(p),len(rr),'keys',rr[0].keys())
    print('sample',str(rr[0])[:1000])
```