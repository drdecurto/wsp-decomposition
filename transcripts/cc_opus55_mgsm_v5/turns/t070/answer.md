```python
# split label is 'transfer'; build 512-row confirmation set
tc=[r['id'] for r in P if r['split']=='transfer']
random.seed(0); sel=random.sample(tc,512); json.dump(sel,open('tc512_ids.json','w')); len(sel)
```