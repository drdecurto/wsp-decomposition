```python
# Hypothesis: construct prompt text exactly like the chat template (thinking disabled)
tc=json.load(open(cfgdir+'/tokenizer_config.json')); ct=tc['chat_template']
i=ct.find('enable_thinking'); print(ct[i-200:i+300])
```