```python
# Do failures have unbalanced braces/quotes inside the explanation text (confusing the bracket counter)?
for i,itm in enumerate(items16):
    c=itm['completion']; j=json.loads(c if i>=8 else c[:-1]); e=j['explanation']
    print(i, len(e), e.count('{'), e.count('}'), e.count('('), e.count(')'), e.count('"'), repr(e[:60]))
```