```python
# Hypothesis: gen_6/gen_8 likely evaluated different edits; compare paired flips and failure categories to choose final edit.
import json, os, collections
work = '$WSP_ROOT/wsp/runs/ocqwen38max_q8b_p10/work'

def load_jsonl(tag):
    return {json.loads(l)['id']: json.loads(l) for l in open(os.path.join(work, tag+'.jsonl'))}

pairs = [('gen_6','gen_6_original','gen_6_edited'), ('gen_8','gen_8_original','gen_8_edited')]
for name, otag, etag in pairs:
    o, e = load_jsonl(otag), load_jsonl(etag)
    ids = sorted(set(o)&set(e))
    corr_o = sum(o[i]['correct'] for i in ids); corr_e = sum(e[i]['correct'] for i in ids)
    wr = [i for i in ids if o[i]['correct'] and not e[i]['correct']]
    rw = [i for i in ids if not o[i]['correct'] and e[i]['correct']]
    fail_o = collections.Counter(r['failure'] for r in o.values() if not r['correct'])
    fail_e = collections.Counter(r['failure'] for r in e.values() if not r['correct'])
    print(name, 'acc', corr_o, corr_e, 'wrong->right', len(wr), 'right->wrong', len(rw))
    print(' fail_o', dict(fail_o))
    print(' fail_e', dict(fail_e))
    print()
```