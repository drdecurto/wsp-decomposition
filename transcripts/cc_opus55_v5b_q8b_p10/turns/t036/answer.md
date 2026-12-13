```python
# Understand current L34 edit: low-rank structure? and tf2 items content
U,S,Vh=torch.linalg.svd(d,full_matrices=False)
print('top sv',S[:6].tolist())
it2=json.load(open(W+'/tf2_items.json')); print(len(it2), str(it2[0])[:400])
print(json.load(open(W+'/split.json')).keys() if isinstance(json.load(open(W+'/split.json')),dict) else 'list')
print(open(W+'/.kq').read()[:300] if os.path.isfile(W+'/.kq') else os.listdir(W+'/.kq')[:5])
```