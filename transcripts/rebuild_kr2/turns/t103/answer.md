```python
# Keep the matched reconstruction unchanged and inspect the saved 128-row dose-panel IDs for the final strength check.
dose_ids=json.load(open(WORK+'/dose128_ids.json'))
print('dose panel',len(dose_ids),dose_ids[:3])
print('current edit',edited())
print('saved norm match',[(r['name'],round(r['saved_pct'],3),r['reported_pct']) for r in rebuild_info])
```