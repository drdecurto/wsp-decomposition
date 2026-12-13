```python
# Hypothesis: gen_1 = original baseline (15% acc); gen_2 maybe a prompt variant; summarize failures by view/status
for g in ['gen_1.jsonl','gen_2.jsonl']:
    df=pd.DataFrame([json.loads(l) for l in open(g)])
    print('==',g,len(df),'acc',df.correct.mean().round(3),'meanTok',df.completion_tokens.mean().round(0))
    print(df.failure.value_counts().to_dict())
    print(df.groupby('view').correct.mean().round(2).to_dict())
    print(df.groupby('family').correct.mean().round(2).to_dict())
print(os.listdir('fwd_3')); 
m=[f for f in os.listdir('fwd_3') if f.endswith('.json')]
for f in m: print(f, open('fwd_3/'+f).read()[:500])
print(open('.kq').read()[:300] if os.path.isfile('.kq') else os.listdir('.kq'))
```