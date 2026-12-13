```python
# Hypothesis: in gen_2, responses that kept a proper '{' + explanation-first are much more accurate than baseline
FENCE=chr(96)*3
def cat(s):
    if s.startswith('{\n  "explanation'): return 'brace_expl'
    if s.startswith(FENCE): return 'fence'
    if s.startswith('"expl'): return 'noBrace'
    return 'other'
G2=pd.read_json('gen_2.jsonl',lines=True); G2['start']=G2.response.map(cat)
print(G2.groupby('start').agg(n=('correct','size'),acc=('correct','mean')).round(3))
g=G2[G2.start=='brace_expl']; print(g.failure.value_counts().to_dict()); print(g.groupby('family').correct.mean().round(2).to_dict())
m=G1[['id','correct']].merge(g[['id','correct']],on='id',suffixes=('_o','_e')); print('paired: orig',m.correct_o.mean().round(3),'explfirst',m.correct_e.mean().round(3), len(m))
print(g[~g.correct].response.iloc[3][:500])
```