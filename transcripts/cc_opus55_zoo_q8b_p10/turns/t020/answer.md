```python
# Prepare prompt-variant experiment: does derivation-first (explanation key first, exact fractions) fix arithmetic?
suffix='\nWrite the "explanation" key FIRST: work the problem step by step with exact fractions (never decimals), then give "status", "facts" and "answer". Reduce fractions fully.'
ids=list(S.id); Pi=P.set_index('id')
prompts=[Pi.loc[i,'prompt'][-1]['content']+suffix for i in ids]
json.dump(ids,open('diag1.json','w')); json.dump(prompts,open('prompts_df.json','w'))
print(prompts[0][-300:])
```