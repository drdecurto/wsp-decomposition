Now I understand the format. Let me survey families and views with their gold statuses and structure.```python
# Survey: gold status by view/family; example problems per family; gold explanation lengths
import json, collections, statistics
rows=[json.loads(l) for l in open('$WSP_ROOT/wsp/practice/practice.jsonl')]
def parse_gold(r):
    try: return json.loads(r['gold_response'])
    except: return None
st=collections.Counter(); stv=collections.defaultdict(collections.Counter)
for r in rows:
    g=parse_gold(r)
    s=g.get('status') if g else 'PARSE_ERR'
    st[s]+=1; stv[r['view']][s]+=1
print('STATUS TOTAL:',dict(st))
for v in sorted(stv): print('VIEW',v,dict(stv[v]))
# explanation length in gold
el=[len(parse_gold(r)['explanation']) for r in rows if parse_gold(r) and parse_gold(r).get('explanation')]
print('GOLD EXPL len mean %.0f p50 %d p95 %d'%(statistics.mean(el),sorted(el)[len(el)//2],sorted(el)[int(.95*len(el))]))
print(collections.Counter(len(x) for x in el).most_common(6))
# one example per family
for f in ['affine','energy','mean','product','rate','variance']:
    ex=next(r for r in rows if r['family']==f and r['view']=='base' and r['language']=='en')
    print('--- FAM',f,'---')
    print('U:',ex['prompt'][1]['content'][:230].replace('\n',' | '))
    print('G:',json.dumps(parse_gold(ex),ensure_ascii=False)[:260])
```