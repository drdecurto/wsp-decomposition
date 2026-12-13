```python
# Recover the full experimental record and compare the saved E6 dose specification with measured sweep results.
work=os.getcwd()
print(open('notes.md').read())
print('\nFILES')
for p in sorted(glob.glob('*')):
    if os.path.isfile(p): print(p, os.path.getsize(p))
print('\nADAPTERS')
for a in ADAPTERS: print(a, ZOO_INFO[a].get('description',''))
for f in ['e3_spec.json','e6_spec.json','e1_names.json','e2_names.json']:
    if os.path.exists(f): print(f, open(f).read()[:3000])
```