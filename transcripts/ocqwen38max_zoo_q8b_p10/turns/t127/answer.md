```python
# Hypothesis: gen_8_s3's gains over original can be quantified via paired transitions; invalid_json examples reveal repair opportunity.
import json, collections
work='$WSP_ROOT/wsp/runs/ocqwen38max_zoo_q8b_p10/work'
def load_jsonl(p):
    return [json.loads(l) for l in open(p)]
orig={d['id']:d for d in load_jsonl(work+'/gen_8_original.jsonl')}
s3={d['id']:d for d in load_jsonl(work+'/gen_8_s3.jsonl')}
ids=list(orig.keys())
wr=rr=ww=rrr=0
trans=collections.Counter()
for i in ids:
    o=orig[i]['correct']; s=s3[i]['correct']
    trans[(o,s)]+=1
print('orig correct, s3 correct counts:', trans)
# transitions by view/family/lang for wrong->right
wr_by=collections.Counter(); ww_by=collections.Counter()
for i in ids:
    if not orig[i]['correct'] and s3[i]['correct']:
        wr_by[(s3[i]['view'],s3[i]['family'])]+=1
    if orig[i]['correct'] and not s3[i]['correct']:
        ww_by[(s3[i]['view'],s3[i]['family'])]+=1
print('wrong->right by view/family', dict(wr_by))
print('right->wrong by view/family', dict(ww_by))
# invalid json examples in s3
inv=[d for d in s3.values() if d.get('failure')=='invalid_json']
print('n invalid', len(inv))
for d in inv[:6]:
    r=d['response']
    print('---', d['language'], d['view'], d['family'], 'tokens', d['completion_tokens'], 'finish', d['finish_reason'])
    print(repr(r[:200]))
    print('...', repr(r[-200:]))
```