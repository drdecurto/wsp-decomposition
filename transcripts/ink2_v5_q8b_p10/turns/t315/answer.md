```python
import json
rows=[json.loads(l) for l in open('gen_1.jsonl')]
gold={}
with open('$WSP_ROOT/wsp/practice_v2/practice.jsonl') as f:
    for line in f:
        r=json.loads(line); gold[r['id']]=r
# Show wrong_facts examples with model vs gold facts
shown=0
for r in rows:
    if r['failure']=='wrong_facts' and shown<8:
        g=gold[r['id']]; gr=json.loads(g['gold_response'])
        try: resp=json.loads(r['response'])
        except: continue
        print('='*30, r['id'], r['family'], r['view'], r['language'])
        print('model facts:', json.dumps(resp.get('facts'), ensure_ascii=False))
        print('gold  facts:', json.dumps(gr.get('facts'), ensure_ascii=False))
        shown+=1
```