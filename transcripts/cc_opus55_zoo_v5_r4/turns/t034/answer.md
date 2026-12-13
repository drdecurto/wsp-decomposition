Strength 1 and 2 do nothing. At strength 4 the edit breaks JSON in 50 of 128 cases but lifts the boundary view from 0.125 to 0.438. I'll read the texts to see what actually changes.

```python
# hypothesis: base wrong_answer is mostly format (decimals / non-reduced) rather than math; s4 invalid_json has a specific breakage pattern
import re
def L(fn): return [json.loads(l) for l in open(fn)]
o = L('gen_2_original.jsonl'); s4 = L('gen_2_s4.jsonl')
print(list(o[0].keys()))
k = [x for x in o[0] if 'text' in x or 'resp' in x or 'compl' in x]
print(k)
```