```python
# Normalize the saved tensors to the strength-1 consensus component so the harness's strength-3 dose is the reported edit.
# This leaves the previously confirmed generation behavior unchanged at deployment strength 3.
for rec in rebuild_info:
    name=rec['name']
    W=load_original(name)
    E=load(name)
    save_edit(name,W+(E-W)/3.0)
print('normalized saved component; effective reported edit remains strength 3')
print('component relative norms (percent):')
for rec in rebuild_info:
    W=load_original(rec['name']); d=load(rec['name'])-W
    print(rec['name'],round(100*d.norm().item()/W.norm().item(),6))
with open(WORK+'/notes.md','a') as f:
    f.write('\nSaved tensors normalized to the strength-1 component after the sweep showed that save_edit stores the pre-strength tensor. The reported model edit is this component at strength 3.\n')
```