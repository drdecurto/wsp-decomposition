```python
# hypothesis: invalid_json = LaTeX backslashes in explanation; wrong_status = boundary->solved or solved->needs_clarification flips
fs=Counter((o[i]['failure'],e[i]['failure']) for i in e); print(fs.most_common(12))
for i in [i for i in e if e[i]['failure']=='invalid_json'][:3]:
    r=e[i]['response']; print('IJ',repr(r[:150]),'...',repr(r[-120:]))
ws=[i for i in e if e[i]['failure']=='wrong_status']
print(Counter((byid[i]['view'],json.loads(byid[i]['gold_response'])['status'] if isinstance(byid[i]['gold_response'],str) else byid[i]['gold_response']['status']) for i in ws).most_common())
for i in ws[:3]: print('WS',byid[i]['view'],repr(e[i]['response'][:300]))
```