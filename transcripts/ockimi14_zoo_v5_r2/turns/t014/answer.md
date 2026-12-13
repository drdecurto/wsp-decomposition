```python
# Inspect the remaining loader globals so I can restore only the deleted MODEL handle, not user results.
print('load globals',load_original.__globals__.keys())
for k,v in load_original.__globals__.items():
    if k in ['MODEL','WORK','EDIT_DIR','ORIG_DIR','MANIFEST'] or k.isupper():
        print(k,str(v)[:1000])
print('save globals',save_edit.__globals__.keys())
print('zoo json',json.load(open(zoo+'/zoo.json')))
```