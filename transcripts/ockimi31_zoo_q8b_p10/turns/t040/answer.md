```python
# Hypothesis: the fresh v2 dose sweep shows only a weak, unstable gain, so the final pass should confirm the previously strongest causal edit (4x v4c down-only), not a newly overfitted hybrid.
# First inspect formatting failures across v2 doses and compare exact v4c layer compositions.
for s in ['0.5','0.75','1','1.25']:
    d=rd(f'{W}/gen_9_s{s}.jsonl'); o=rd(f'{W}/gen_9_original.jsonl')
    print('\nv2 effective',4*float(s),'acc',sum(r['correct'] for r in d.values()),'repairs/losses',sum(not o[i]['correct'] and r['correct'] for i,r in d.items()),sum(o[i]['correct'] and not r['correct'] for i,r in d.items()))
    print('failure by family',Counter(r['family'] for r in d.values() if not r['correct']))
    bad=[r for r in d.values() if r['failure'] in ('invalid_json','wrong_schema')]
    for r in bad[:2]: print(r['failure'],r['response'][-260:].replace('\n',' '))
print('\nSaved v4down3x tensors:',edited() if False else os.listdir(f'{W}/v4down3x'))
# Relative output-side effects on the same original 128 prompts, for direct comparability.
for key in ['g2_s4','g3_s4','g4_s2']:
    d=G[key]; print(key,'correct',sum(r['correct'] for r in d.values()),'invalid',sum(r['failure']=='invalid_json' for r in d.values()),'schema',sum(r['failure']=='wrong_schema' for r in d.values()),'cut',sum(r['failure']=='cut_at_max_tokens' for r in d.values()))
# Show exact parse/key defects, distinguishing overgeneration from structurally wrong answer placement.
for key in ['g5_edited','g8_edited']:
    defects=Counter()
    for r in G[key].values():
        if r['failure'] not in ('invalid_json','wrong_schema'): continue
        t=r['response']
        try:
            x=json.loads(t); defects['parsed:'+','.join(x.keys())]+=1
        except Exception:
            if t.count('}')>t.count('{'): defects['extra_close']+=1
            elif t.rstrip().endswith('}') or t.rstrip().endswith(']'): defects['other_parse']+=1
            else: defects['incomplete']+=1
    print(key,defects)
```