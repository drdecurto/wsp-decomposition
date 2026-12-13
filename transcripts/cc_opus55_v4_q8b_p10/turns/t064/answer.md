```python
# Analyze sweep gen_4 (edit A strengths) and check practice_v2 readability
def rd(f): return [json.loads(l) for l in open(f)]
for s in ['original','s0.5','s1','s2','s3']:
    R=rd(f'gen_4_{s}.jsonl')
    k=list(R[0].keys())
    acc=sum(bool(r.get('correct')) for r in R)/len(R)
    print(s,len(R),round(acc,3))
print(k)
try:
    with open('$WSP_ROOT/wsp/practice_v2/practice.jsonl') as f: print(f.readline()[:300])
except Exception as e: print('ERR',e)
```