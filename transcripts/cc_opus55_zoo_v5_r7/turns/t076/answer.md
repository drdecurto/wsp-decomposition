```python
# Excerpts of invalid_json / wrong_schema / cut responses
from collections import Counter
for f in ['invalid_json','wrong_schema','cut_at_max_tokens']:
    xs=[e for e in E if e['failure']==f]; print(f,len(xs), Counter(e['family'] for e in xs))
    for e in xs[:4]: print('  ', e['language'], repr(e['response'][:120]), '...', repr(e['response'][-80:]))
```