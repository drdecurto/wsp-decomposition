```python
# re-check practice_v2 access; dataframe info; used ids
pv2='$WSP_ROOT/wsp/practice_v2'
try: print(os.listdir(pv2))
except Exception as e: print('ERR',e)
print(PRACTICE, df.shape, df.columns.tolist()[:12]); print(df.family.value_counts().to_dict())
used=set()
for f in ['diag_ids.json','p3_ids.json','sweep6_ids.json','sweep7_ids.json']:
    x=json.load(open(f)); used|=set(x if isinstance(x,list) else x.get('ids',[]))
print(len(used))
```