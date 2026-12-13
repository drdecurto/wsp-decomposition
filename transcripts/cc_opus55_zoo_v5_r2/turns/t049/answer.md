```python
# Look at a gold response
RW={r['id']:r for r in rows} if isinstance(rows,list) else {r['id']:r for r in df.to_dict('records')}
print(RW[sw[3]]['gold_response'][:700])
```