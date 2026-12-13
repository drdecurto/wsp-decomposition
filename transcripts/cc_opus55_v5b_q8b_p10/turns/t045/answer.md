```python
# What did fwd_3 (tf1) contain? prompt variants A-E?
it1=json.load(open(W+'/tf1_items.json')); m1=json.load(open(W+'/tf1_meta.json'))
print(len(it1), type(it1[0]), str(it1[0])[:300]); print(str(m1[:12]))
mf3=json.load(open(W+'/fwd_3/meta.json')); print(mf3.get('pool'), mf3.get('n_texts'), os.listdir(W+'/fwd_3'))
for f in fs[8:18]:
    print('=====',os.path.basename(f)); print(open(f).read()[:900])
```