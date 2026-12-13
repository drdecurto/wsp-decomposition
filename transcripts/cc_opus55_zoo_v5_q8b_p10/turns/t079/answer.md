```python
# analyze wrong_status shift in pass 8: expected vs predicted status
def pst(r):
    try: return json.loads(r['response']).get('status')
    except Exception: return 'bad'
O=rd('gen_8_original.jsonl'); E=rd('gen_8_edited.jsonl')
print('orig', collections.Counter((r['expected_status'],pst(r)) for r in O).most_common(8))
print('edit', collections.Counter((r['expected_status'],pst(r)) for r in E).most_common(8))
print(collections.Counter(r['family'] for r in E if r['failure']=='wrong_status'))
x=[r for r in E if r['failure']=='wrong_status'][0]; print(repr(x['response'][:300]))
```