```python
# Inspect concise original/edited response pairs for the seven E3 repairs and one regression.
gain_ids=[pid for pid in orig if ed[pid]['correct'] and not orig[pid]['correct']]
for pid in gain_ids:
    o=orig[pid]; e=ed[pid]
    print('\nID',pid,o['family'],o['view'],o['language'],'origfail',o['failure'])
    print('ORIG',o['response'][:700].replace('\n',' '))
    print('EDIT',e['response'][:700].replace('\n',' '))
print('\nLOSS')
for pid in orig:
    if orig[pid]['correct'] and not ed[pid]['correct']:
        print('ORIG',orig[pid]['response'][:700].replace('\n',' ')); print('EDIT',ed[pid]['response'][:700].replace('\n',' '))
```