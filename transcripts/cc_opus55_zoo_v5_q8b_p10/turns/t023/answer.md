```python
# Quantify: in wrong_answer failures, how often answer values are decimals / JSON numbers (format) vs fraction-but-wrong
def parse(s):
    try: return json.loads(s)
    except: 
        try: return json.loads(s[s.find('{'):s.rfind('}')+1])
        except: return None
cnt=collections.Counter()
for x in G1:
    o=parse(x['response']); 
    if not isinstance(o,dict) or not isinstance(o.get('answer'),dict) or not o['answer']: cnt[(x['failure'],'noans')]+=1; continue
    vals=list(o['answer'].values())
    typ='num' if any(isinstance(v,(int,float)) for v in vals) else ('dec' if any('.' in str(v) for v in vals) else 'str')
    cnt[(x['failure'],typ)]+=1
for kk,v in sorted(cnt.items(),key=lambda t:-t[1]): print(kk,v)
```