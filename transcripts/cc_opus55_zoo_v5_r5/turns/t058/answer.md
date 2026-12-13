```python
# Prepare pass 9: plain vs derive prompts forced to '{\n  "explanation": "' to get contrast at explanation-content start
P5=json.load(open('tf5_texts.json'))
t9=[t+'explanation": "' for t in P5]
print(repr(t9[0][-40:]), repr(t9[300][-60:]))
print([tok.decode([x]) for x in tok.encode(t9[0]).ids[-5:]])
json.dump(t9,open('tf9_texts.json','w'))
```