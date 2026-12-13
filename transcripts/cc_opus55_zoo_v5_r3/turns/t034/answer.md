```python
# Check gold format vs model failure: does the decimal first appear in explanation (upstream) or only in answer field?
rows=[json.loads(l) for l in open('$WSP_ROOT/wsp/practice_v2/practice.jsonl')]
byid={r['id']:r for r in rows}
g=[json.loads(l) for l in open('gen_1.jsonl')]
print(byid[g[0]['id']]['gold_response'][:400])
import re
wa=[x for x in g if x['failure']=='wrong_answer']
c=collections.Counter()
for x in wa:
    t=x['response']; i=t.find('"answer"'); j=t.find('"explanation"')
    ans=t[i:i+120]; 
    c[('dec_ans' if re.search(r'\d\.\d',ans) else 'nodec_ans', 'order_expl_first' if 0<=j<i else 'ans_first')]+=1
print(c)
print(collections.Counter(x['family'] for x in g), collections.Counter(x['family'] for x in wa))
```