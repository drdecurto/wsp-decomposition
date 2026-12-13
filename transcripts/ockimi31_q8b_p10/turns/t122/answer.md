```python
# Inspect persisted diagnostics and current candidate using the actual work directory.
work=os.getcwd()
print('work',work)
print('notes tail:\n',open(work+'/notes.md').read()[-12000:])
print('work files',[(os.path.basename(p),os.path.getsize(p)) for p in glob.glob(work+'/*') if os.path.isfile(p)][:100])
print('dirs',[os.path.basename(p) for p in glob.glob(work+'/*') if os.path.isdir(p)])
print('edited',edited())
print('interesting vars',[k for k in globals() if not k.startswith('_')][-120:])
```