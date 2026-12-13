```python
# Hypothesis: stronger consensus (actual 4x mean LoRA) crosses a useful exact-reasoning regime while suppressing the malformed suffixes seen at intermediate strengths; inspect subgroup tradeoffs, then confirm it on all 512 held-out groups.
import pandas as pd, numpy as np, torch, json, os
S0=pd.read_json('gen_9_original.jsonl',lines=True).set_index('id')
S05=pd.read_json('gen_9_s0.5.jsonl',lines=True).set_index('id')
S075=pd.read_json('gen_9_s0.75.jsonl',lines=True).set_index('id')
S125=pd.read_json('gen_9_s1.25.jsonl',lines=True).set_index('id')
S15=pd.read_json('gen_9_s1.5.jsonl',lines=True).set_index('id')
S2=pd.read_json('gen_9_s2.jsonl',lines=True).set_index('id')
Ds={'orig':S0,'x1':S05,'x1.5':S075,'x2.5':S125,'x3':S15,'x4':S2}
for col in ['family','language']:
 z=pd.DataFrame({k:v.correct for k,v in Ds.items()}).join(S0[[col]])
 print('\n',col); print(z.groupby(col).mean().round(3).to_string())
# Show only short response endings illustrating serialization recovery at x4.
for i in S075.index[S075.failure.eq('invalid_json')][:4]:
 print('\nid',i,S075.loc[i,'language'],S075.loc[i,'family'],'x1.5',repr(S075.loc[i,'response'][-130:]),'x4',repr(S2.loc[i,'response'][-130:]))
# Restore JSON-consensus backup and apply actual factor 4 (rank <= 48 per tensor).
for n in edited():
 w=torch.load('best_candidates/json_consensus_x2/'+n.replace('.','__')+'.pt',weights_only=True)
 o=load_original(n)
 save_edit(n,o+2*(w-o))
print('\nselected x4 relative sizes')
for n in edited():
 d=load(n)-load_original(n); print(n,round(float(d.norm()/load_original(n).norm()),6))
with open('notes.md','a') as f:
 f.write('\nCandidate4 dose on dev128 (actual multiplier of six-seed mean): x1 .2344, x1.5 .2656, x2.5 .2734, x3 .2734, x4 .2969 vs orig .2344. At x4 invalid=1 schema=1 (vs x1.5 invalid=24) and 15 w->r/7 r->w. Save x4 for full512 confirmation.\n')
```