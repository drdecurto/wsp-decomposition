```python
# Inspect chat template and prompt format to build raw texts
tc=json.load(open(MODEL+'/tokenizer_config.json')) if os.path.exists(MODEL+'/tokenizer_config.json') else {}
ct=tc.get('chat_template','')
print(len(ct)); i=ct.find('enable_thinking'); print(ct[i-300:i+300])
r0=Pid[sw[0]]; print([m['role'] for m in r0['prompt']], repr(r0['prompt'][0]['content'][:200]))
```