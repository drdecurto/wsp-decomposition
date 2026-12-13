```python
# Inspect which adapters/doses produced each saved edit and evaluate seed consistency of the selected gate directions.
print('e1 backup files',glob.glob('e1_backup/*')[:20])
print('alignment columns',list(al.columns))
print(al[al['name'].isin(json.load(open('e3_spec.json'))['names'])].to_string(index=False))
print('\nCROSS COLUMNS',list(cr.columns))
print(cr[cr['name'].isin(json.load(open('e3_spec.json'))['names'])].to_string(index=False))
print('\nADAPTER STATS COLS',list(ast.columns))
print(ast[ast['name'].isin(json.load(open('e3_spec.json'))['names'])].to_string(index=False)[:8000])
# inspect edited delta relative to zoo deltas by cosine, for selected tensors
for name in json.load(open('e3_spec.json'))['names']:
    cur=load(name); base=load_original(name); d=(cur-base).flatten()
    print('\n',name,'edit rel',float(d.norm()/base.norm()),'dose infer')
    for a in ['v2_mined','v2_random','v3_mined','v4c_8b_s1']:
        z=adapter_delta(a,name).flatten()
        cos=float(torch.dot(d,z)/(d.norm()*z.norm()))
        ratio=float(torch.dot(d,z)/torch.dot(z,z))
        print(a,'cos',round(cos,3),'coef',round(ratio,3))
```