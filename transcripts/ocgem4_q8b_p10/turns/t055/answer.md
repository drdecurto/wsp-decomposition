```python
# Reload gen_1 and check token sequences at start of assistant responses
from collections import Counter, defaultdict
from fractions import Fraction

gen1 = [json.loads(line) for line in open("gen_1.jsonl")]
practice_by_id = {}
with open(os.path.join(PRACTICE, "practice.jsonl")) as f:
    for line in f:
        row = json.loads(line)
        practice_by_id[row['id']] = row

first_tokens = Counter()
for x in gen1:
    ids = tok.encode(x['response']).ids
    toks = [tok.id_to_token(i) for i in ids[:15]]
    first_tokens[tuple(toks[:8])] += 1

for k, v in first_tokens.most_common(10):
    print(v, k)
```