

```python
WORK='$WSP_ROOT/wsp/runs/q27_zoo_v5/work'
print(os.listdir(WORK))
print(os.listdir(os.path.join(WORK,'edited')))
# check existing edited names
edits=[f for f in os.listdir(os.path.join(WORK,'edited')) if not f.endswith('.lock')]
print('edits', edits)
# load stats
stats=json.load(open('$WSP_ROOT/wsp/practice_v2/stats.json'))
print(stats)
# load practice, group by group_id, family, language, view
data=[json.loads(l) for l in open('$WSP_ROOT/wsp/practice_v2/practice.jsonl')]
print(len(data))
groups=defaultdict(list)
for r in data:
    groups[r['group_id']].append(r)
print('groups', len(groups))
practice=[r for r in data if r['split']=='practice']
tc=[r for r in data if r['split']=='transfer_check']
print('practice rows', len(practice), 'tc rows', len(tc))
print('practice groups', len(set(r['group_id'] for r in practice)), 'tc groups', len(set(r['group_id'] for r in tc)))
print('families', Counter(r['family'] for r in data))
print('languages', Counter(r['language'] for r in data))
print('views', Counter(r['view'] for r in data))
# gold statuses
print('statuses', Counter(json.loads(r['gold_response'])['status'] for r in data))
# sample one prompt and gold
r0=practice[0]
print('sample id', r0['id'], r0['group_id'], r0['language'], r0['view'], r0['family'])
print('prompt len', len(r0['prompt']), type(r0['prompt']))
# prompt likely list messages
try:
    for m in r0['prompt'][:2]:
        print(m[:300] if isinstance(m,dict) else str(m)[:300])
except Exception as e:
    print(r0['prompt'][:500])
print('gold', r0['gold_response'][:500])
print('world', r0['world'] if 'world' in r0 else None)
# token counts
for r in practice[:10]:
    prompt_text=''
    if isinstance(r['prompt'],list):
        prompt_text='\n'.join(str(m.get('content','')) for m in r['prompt'])
    else:
        prompt_text=str(r['prompt'])
    toks=tok.encode(prompt_text)
    print(r['id'], len(toks), 'gold chars', len(r['gold_response']))
```