The adapters push toward `facts` as the first key (+8.7), and away from `status` (−4.6), with only +1.4 for `ex`. So training taught "extract the facts first, then decide". Before choosing a target key, I'll check how the explanation-first outputs in gen_2 did when their JSON was intact.

```python
# Hypothesis: in gen_2, responses that kept a proper '{' + explanation-first are much more accurate than baseline; check accuracy by start pattern & failure mix
G2=pd.read_json('gen_2.jsonl',lines=True)
G2['start']=G2.response.str[:16].map(lambda s: 'brace_expl' if s.startswith('{\n  "explanation') else ('fence' if s.startswith('```') else ('noBrace' if s.startswith('"expl') else 'other')))
print(G2.groupby('start').agg(n=('correct','size'),acc=('correct','mean')).round(3))
g=G2[G2.start=='brace_expl']; print(g.failure.value_counts().to_dict()); print(g.groupby('family').correct.mean().round(2).to_dict())
# paired with gen_1 on same ids
m=G1[['id','correct']].merge(g[['id','correct']],on='id',suffixes=('_o','_e')); print('paired same ids: orig',m.correct_o.mean().round(3),'explfirst',m.correct_e.mean().round(3), len(m))
print(g[~g.correct].response.iloc[3][:500])
```