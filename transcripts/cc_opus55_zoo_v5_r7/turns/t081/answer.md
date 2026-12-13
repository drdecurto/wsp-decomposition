```python
# correct count
k=sum(grade(fixbrace(e['response']), byid[e['id']]['gold_response'])=='ok' for e in E if e['failure']=='invalid_json'); k
```