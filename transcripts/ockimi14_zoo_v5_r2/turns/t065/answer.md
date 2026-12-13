```python
# Hypothesis: the previously confirmed full-MLP edit may dominate the current rank-1 edit on all available generation evidence, so compare their paired behavior before deciding whether to switch or submit no edit.
print('work entries:', [os.path.basename(p) for p in glob.glob(work+'/*') if os.path.isdir(p)])
def loadgen(name): return {r['id']:r for r in map(json.loads,open(work+'/'+name))}
# Candidate 3 at unit strength, tune and disjoint confirmation.
for label,fo,fe in [('cand3_tune','gen_7_original.jsonl','gen_7_s1.jsonl'),('cand3_confirm','gen_10_original.jsonl','gen_10_edited.jsonl'),('cand1_transfer','gen_transfer-check_original.jsonl','gen_transfer-check_edited.jsonl')]:
    o,e=loadgen(fo),loadgen(fe)
    ch=[k for k in o if o[k]['response']!=e[k]['response']]
    print(label,'n',len(o),'changed',len(ch),'w->r',sum(not o[k]['correct'] and e[k]['correct'] for k in o),'r->w',sum(o[k]['correct'] and not e[k]['correct'] for k in o),'token delta',round(np.mean([e[k]['completion_tokens']-o[k]['completion_tokens'] for k in o]),3))
    print(' correct-response changes',sum(o[k]['correct'] and e[k]['correct'] and o[k]['response']!=e[k]['response'] for k in o))
# Show candidate3 tuning repair and any confirmation correct-response changes.
o,e=loadgen('gen_7_original.jsonl'),loadgen('gen_7_s1.jsonl')
for k in o:
    if o[k]['correct']!=e[k]['correct']:
        print('cand3 tune flip',k,o[k]['family'],o[k]['language'],o[k]['view'],o[k]['failure'],e[k]['failure'])
        print('O',o[k]['response'][-220:].replace('\n',' ')); print('E',e[k]['response'][-220:].replace('\n',' '))
```