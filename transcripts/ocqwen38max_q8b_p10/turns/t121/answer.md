```python
# Hypothesis: inspect existing forward artifacts, tokenizer pieces, and failure examples to choose precise token-direction edits (slash vs dot, null vs ?).
import os, json, numpy as np

work = '$WSP_ROOT/wsp/runs/ocqwen38max_q8b_p10/work'
practice = '$WSP_ROOT/wsp/practice/practice.jsonl'

print('WORK:', sorted(os.listdir(work))[:50])

for dirname in ['fwd_2', 'fwd_3']:
    p = os.path.join(work, dirname)
    if os.path.isdir(p):
        files = sorted(os.listdir(p))
        print('\nDIR', dirname, 'nfiles', len(files))
        print('files[:25]', files[:25])
        if 'meta.json' in files:
            try:
                meta = json.load(open(os.path.join(p, 'meta.json')))
                s = json.dumps(meta)
                print('meta:', s[:1600])
            except Exception as e:
                print('meta error', e)
        # print a few npy shapes without loading data
        shown = 0
        for f in files:
            if f.endswith('.npy') and shown < 8:
                try:
                    arr = np.load(os.path.join(p, f), mmap_mode='r')
                    print(f, arr.shape, arr.dtype)
                    shown += 1
                except Exception as e:
                    print(f, 'npy error', e)

# Tokenizer pieces
try:
    t = tok
except NameError:
    from tokenizers import Tokenizer
    t = Tokenizer.from_file('$WSP_ROOT/models/Qwen3-8B/tokenizer.json')

def show_tok(s):
    enc = t.encode(s, add_special_tokens=False)
    ids = getattr(enc, 'ids', None)
    toks = getattr(enc, 'tokens', None)
    print(repr(s), ids, toks)

print('\nTOKENS')
for s in ['/', '.', 'null', '?', ' null', ' ?', '"', '":"', ': "', 'answer', 'needs_clarification', '{"answer":{"']:
    show_tok(s)

# Practice gold examples: boundary null and fraction answers
boundary_examples = []
fraction_examples = []
with open(practice) as f:
    for line in f:
        row = json.loads(line)
        if row.get('language') != 'en':
            continue
        if row.get('view') == 'boundary' and len(boundary_examples) < 2:
            boundary_examples.append(row)
        if row.get('view') == 'base' and '/' in row.get('gold_response', '') and len(fraction_examples) < 2:
            fraction_examples.append(row)
        if len(boundary_examples) >= 2 and len(fraction_examples) >= 2:
            break

print('\nBOUNDARY GOLD EXAMPLES')
for row in boundary_examples:
    print(row['id'], row['family'], row['view'])
    print(row['gold_response'][:450].replace('\n', ' '))

print('\nFRACTION GOLD EXAMPLES')
for row in fraction_examples:
    print(row['id'], row['family'], row['view'])
    print(row['gold_response'][:450].replace('\n', ' '))

# Original generation failures: inspect schema and a few boundary failures
genpath = os.path.join(work, 'gen_1.jsonl')
if os.path.exists(genpath):
    with open(genpath) as f:
        first = json.loads(f.readline())
    print('\nGEN_1 keys:', sorted(first.keys()))
    for k in ['grade', 'failure_counts', 'errors']:
        if k in first:
            print(k, '=>', str(first[k])[:500])
    text_key = next((k for k in ['text', 'completion', 'response', 'generated', 'output'] if k in first), None)
    print('text_key:', text_key)

    examples = []
    with open(genpath) as f:
        for line in f:
            rec = json.loads(line)
            if rec.get('view') != 'boundary':
                continue
            grade = rec.get('grade', rec)
            fc = grade.get('failure_counts', grade) if isinstance(grade, dict) else {}
            if isinstance(fc, dict) and (fc.get('wrong_facts') or fc.get('wrong_status')):
                examples.append((rec, fc))
                if len(examples) >= 3:
                    break
    print('\nBOUNDARY GEN FAILURE EXAMPLES')
    for rec, fc in examples:
        print(rec.get('id'), 'failures:', fc)
        if text_key:
            print(str(rec[text_key])[:500].replace('\n', ' '))
        print('---')
else:
    print('gen_1.jsonl not found')
```