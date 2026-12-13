```python
# Hypothesis check: what did sweep pass 4 show? Summarize accuracy and failure counts per strength from gen_4 files
import collections
for f in ['gen_4_original.jsonl','gen_4_s-2.jsonl','gen_4_s1.jsonl','gen_4_s2.jsonl','gen_4_s4.jsonl']:
    rows=[json.loads(l) for l in open(f)]
    k=list(rows[0].keys())
    acc=sum(bool(r.get('correct')) for r in rows)/len(rows)
    fc=collections.Counter(r.get('failure') or r.get('fail') or '' for r in rows)
    print(f,len(rows),round(acc,3),dict(fc))
print(k)
print(json.load(open('sweep_A.json')) if os.path.getsize('sweep_A.json')<3000 else 'big')
print(open('tensor_stats.csv').read()[:1500])
```