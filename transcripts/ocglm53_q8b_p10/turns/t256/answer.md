```python
# Facts failure is small; main issue is decimal answers + status. Focus: WHAT DOES '?'/null DECISION LOOK LIKE at the value
# position after colon for missfact? top1 ' "?' means model predicts the 2-char token ' "?'. Understand tokenization of gold facts null:
# gold facts values for missing are null (JSON). Model writes ' "?'. What does gold completion look like for boundary rows?
import json, os, collections
W='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work'
prac={}
for l in open('$WSP_ROOT/wsp/practice/practice.jsonl'):
    r=json.loads(l); prac[r['id']]=r
bs=[d for d in prac.values() if d['view']=='boundary']
print('n boundary',len(bs))
print('example gold:',bs[0]['gold_response'])
print('user msg tail:',bs[0]['prompt'][-1]['content'][-200:])
# tokenization of ' null' vs ' "?'
for s in [' null',' \"?','\"?',' null,','\": null','\": \"?']:
    print(repr(s), tok.encode(s).ids, [tok.decode([t]) for t in tok.encode(s).ids])
# how many boundary gold facts have null vs '?'
cnt=collections.Counter()
for d in bs:
    g=json.loads(d['gold_response'])
    for k,v in g['facts'].items(): cnt[('null' if v is None else ('num' if str(v)[0].isdigit() else 'str'))]+=1
print('gold facts value types in boundary:',dict(cnt))
# what does the user message say about missing facts? search for '?' in prompt
ex=[d for d in bs if d['language']=='en'][:2]
for d in ex:
    u=d['prompt'][-1]['content']
    print('--- EN user msg:'); print(u[:500])
```