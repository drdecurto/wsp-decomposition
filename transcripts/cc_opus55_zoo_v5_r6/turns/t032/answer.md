```python
# Pass 3 (unrecorded) was a sweep of current edit (L34/35 8 tensors): summarize accuracy & failures per strength
import collections
def summ(f):
    rows=[json.loads(l) for l in open(f)]
    k=rows[0].keys()
    return rows
r=summ('gen_3_original.jsonl'); print(list(r[0].keys()))
for f in ['gen_3_original.jsonl','gen_3_s0.67.jsonl','gen_3_s1.33.jsonl','gen_3_s2.jsonl']:
    rows=summ(f)
    acc=sum(bool(x.get('correct')) for x in rows)/len(rows)
    fc=collections.Counter(x.get('failure') or x.get('fail') for x in rows)
    print(f,len(rows),round(acc,3),fc.most_common(6))
print(json.load(open('tf4_meta.json')) if os.path.getsize('tf4_meta.json')<2000 else str(json.load(open('tf4_meta.json')))[:400])
```