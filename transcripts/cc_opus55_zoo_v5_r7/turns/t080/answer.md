```python
# sanity check grade output
e=[e for e in E if e['failure']=='invalid_json'][0]
print(grade(fixbrace(e['response']), byid[e['id']]['gold_response']), grade(e['response'], byid[e['id']]['gold_response']))
c=[e for e in E if e['correct']][0]; print(grade(c['response'], byid[c['id']]['gold_response']))
```