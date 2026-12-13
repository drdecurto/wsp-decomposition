```python
# Hypothesis: previous forward/analysis artifacts contain usable directions/positions; inspect them and gen_1 failure field before choosing an edit.
import os, json, pickle, numpy as np

work = '$WSP_ROOT/wsp/runs/ocqwen38max_q8b_p10/work'

# fwd_4 and fwd_5 metadata/shapes
for d in ['fwd_4', 'fwd_5']:
    p = os.path.join(work, d)
    print('\n===', d)
    if not os.path.isdir(p):
        print('missing'); continue
    files = sorted(os.listdir(p))
    print('files', files[:30])
    if 'meta.json' in files:
        meta = json.load(open(os.path.join(p, 'meta.json')))
        s = json.dumps(meta)
        print('meta:', s[:2200])
    for f in files:
        if f.endswith('.npy'):
            try:
                a = np.load(os.path.join(p, f), mmap_mode='r')
                print(f, a.shape, a.dtype)
            except Exception as e:
                print(f, 'ERR', e)

# tf item/label files
for f in ['tf_items.json','tf_labels.json','tf2_items.json','tf2_labels.json','tf3_items.json','tf4_items.json','tf4_labels.json','tf5_items.json','tf5_labels.json']:
    p = os.path.join(work, f)
    if os.path.exists(p):
        try:
            obj = json.load(open(p))
            print('\n', f, type(obj), len(obj))
            if isinstance(obj, list):
                print(json.dumps(obj[:2])[:1200])
            elif isinstance(obj, dict):
                ks = list(obj.keys())[:5]
                print(ks, {k: str(obj[k])[:300] for k in ks})
        except Exception as e:
            print(f, 'ERR', e)

# tf5_decpos pickle
p = os.path.join(work, 'tf5_decpos.pkl')
if os.path.exists(p):
    try:
        obj = pickle.load(open(p,'rb'))
        print('\ntf5_decpos.pkl', type(obj), len(obj))
        if isinstance(obj, dict):
            ks = list(obj.keys())[:10]
            print(ks)
            for k in ks[:3]: print(k, str(obj[k])[:300])
        elif isinstance(obj, list):
            print(obj[:3])
    except Exception as e:
        print('tf5_decpos ERR', e)

# small npy artifacts shapes/norms (not full)
for f in ['A_bg.npy','A_dec.npy','d_null_pre_final.npy','v_ans.npy','v_null.npy','v_null_all.npy','v_null_all_35.npy','v_null_all_L35_final.npy','v_null_fisher_L35.npy','v_null_k100.npy','v_null_s.npy','w_null_34.npy','w_null_35.npy','w_slash_34.npy','w_slash_35.npy']:
    p = os.path.join(work, f)
    if os.path.exists(p):
        try:
            a = np.load(p, mmap_mode='r')
            # compute tiny stats by sampling if large
            if a.size <= 10_000_000:
                b = np.asarray(a).ravel()
                print(f, a.shape, a.dtype, 'norm', float(np.linalg.norm(b)) if b.size<20_000_000 else 'na', 'mean', float(b.mean()), 'std', float(b.std()))
            else:
                print(f, a.shape, a.dtype, 'large')
        except Exception as e:
            print(f, 'ERR', e)

# gen_1: inspect failure field and examples
gp = os.path.join(work, 'gen_1.jsonl')
recs = []
with open(gp) as f:
    for line in f:
        recs.append(json.loads(line))
print('\ngen_1 n', len(recs))
print('keys', sorted(recs[0].keys()))
false = [r for r in recs if not r['correct']]
print('n false', len(false))
print('sample false:', {k: str(false[0][k])[:200] for k in ['id','family','view','failure','finish_reason']})

# failure counts simple
from collections import Counter
fc = Counter()
for r in recs:
    if r['correct']: continue
    f = r.get('failure')
    if isinstance(f, list):
        for x in f: fc[x] += 1
    else:
        fc[str(f)] += 1
print('\nfailure counts:', fc.most_common())

# boundary failures examples with response excerpts
print('\nBoundary false examples')
cnt=0
for r in recs:
    if r['view']=='boundary' and not r['correct'] and cnt<5:
        cnt += 1
        print(r['id'], r['family'], r['language'], 'failure:', r.get('failure'), 'expected_status', r.get('expected_status'))
        print('resp:', r['response'][:350].replace('\n',' '))
        print('---')

# product failures examples
print('\nProduct false examples')
cnt=0
for r in recs:
    if r['family']=='product' and not r['correct'] and cnt<3:
        cnt += 1
        print(r['id'], r['view'], r['language'], 'failure:', r.get('failure'))
        print('resp:', r['response'][:350].replace('\n',' '))
        print('---')
```