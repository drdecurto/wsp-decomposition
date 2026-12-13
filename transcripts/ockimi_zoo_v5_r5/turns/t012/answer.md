```python
# Hypothesis: the failed first edit may still improve rational formatting while other selected components corrupt JSON; compare failure transitions and textual mechanisms by strength.
def loadgen(path): return [json.loads(x) for x in open(path)]
gs={s:loadgen(f'{WORK}/gen_2_s{s}.jsonl') for s in ['0.5','1','2','3']}
go=loadgen(f'{WORK}/gen_2_original.jsonl')
for s,gg in gs.items():
    diff=sum(a['response']!=b['response'] for a,b in zip(go,gg))
    dec=frac=near=0
    for g in gg:
        try:
            o=json.loads(g['response']); vals=list(o.get('answer',{}).values())
            dec+=any(isinstance(v,str) and '.' in v for v in vals)
            frac+=any(isinstance(v,str) and '/' in v for v in vals)
        except: pass
    print('strength',s,'changed_text',diff,'decimal responses',dec,'fraction responses',frac,'correct',sum(g['correct'] for g in gg))
for s in ['1','2','3']:
    print('\n=== strength',s)
    shown=0
    for a,b in zip(go,gs[s]):
        if a['response']!=b['response'] and (not a['correct'] or not b['correct']):
            print(a['id'],a['family'],a['view'],'orig',a['failure'],'new',b['failure'])
            print('O',a['response'][:220].replace('\n',' '))
            print('E',b['response'][:300].replace('\n',' '))
            shown+=1
            if shown==5: break
# aggregate residual deltas by type and effective rank/singular spectrum to find whether consensus is too diffuse
with open(f'{WORK}/notes.md','a') as f:
    f.write('Consensus8 sweep on initial val128: original .1406; strengths .5/1/2/3 = .1406/.1406/.1172/.1016. No correct flips at <=1. At 2/3 invalid_json grows to 35/62; reject this candidate at those settings. Need component ablation and better localization.\n')
```