

```python
# H: read gen_1.jsonl, parse generations vs gold, categorize failures with examples
WORK='$WSP_ROOT/wsp/runs/q27_zoo_v5/work'
import json, re
from fractions import Fraction
rows=[json.loads(l) for l in open(WORK+'/gen_1.jsonl')]
print('n rows', len(rows))
print('keys', rows[0].keys())
print('sample row:', {k:(str(v)[:200]) for k,v in rows[0].items()})
```