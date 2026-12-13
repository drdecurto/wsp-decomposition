```python
# Overall remaining failure categories after edit (pass6), by language
c=collections.Counter((ee[i]['language'],ee[i]['failure']) for i in ids if ee[i]['failure'])
byf=collections.Counter(ee[i]['failure'] for i in ids if ee[i]['failure']); print(byf)
print(sorted(c.items(), key=lambda x:-x[1])[:15])
cut=[i for i in ids if ee[i]['failure']=='cut_at_max_tokens']
for i in cut[:4]: print(ee[i]['language'], repr(ee[i]['response'][-200:]))
```