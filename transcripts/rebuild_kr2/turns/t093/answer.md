```python
# Read the preserved metrics and identify which saved candidate, if any, matches the report.
for root,dirs,files in os.walk(WORK):
    for fn in files:
        p=os.path.join(root,fn)
        print(os.path.relpath(p,WORK),os.path.getsize(p))
print('\nJSON CONTENTS')
for fn in sorted(glob.glob(WORK+'/*.json')):
    print('\n###',os.path.basename(fn))
    try: print(json.dumps(json.load(open(fn)),indent=2)[:14000])
    except Exception as e: print(e)
print('\nEDITED',edited())
for k in ['In','_ih','Out','_oh']:
    print(k, type(globals().get(k)), len(globals().get(k,[])))
```