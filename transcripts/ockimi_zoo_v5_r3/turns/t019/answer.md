```python
# Inspect the forward tool's per-text metadata to align original/gold states at the answer tokens.
print('dir entries',os.listdir(f4))
for fn in os.listdir(f4):
    if not fn.endswith('.npy'):
        print(fn,open(f4+'/'+fn).read()[:5000])
# Check padded values and n_tokens mapping; meta order should match items.
print('n_tokens',meta['n_tokens'])
print('items ids',[x['id'] for x in items])
print('gold lens response token approximations',[(len(items[i]['completion']),meta['n_tokens'][i]) for i in range(4)])
```