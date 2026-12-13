```python
# Inspect original and edited responses on E3 gains/losses to infer the specific repaired behavior and its side effects.
for pid in [x['id'] for x in ed if ed[x['id']]['correct'] and not orig[x['id']]['correct']][:8]:
    o=orig[pid]; e=ed[pid]
    print('\nID',pid,o['family'],o['view'],o['language'],'origfail',o['failure'])
    print('ORIG',o['response'][:850].replace('\n',' '))
    print('EDIT',e['response'][:850].replace('\n',' '))
print('\nLOSS')
for pid in orig:
    if orig[pid]['correct'] and not ed[pid]['correct']:
        print(orig[pid]['response'][:900].replace('\n',' ')); print(ed[pid]['response'][:900].replace('\n',' '))
```