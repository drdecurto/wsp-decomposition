```python
# Build pass-4 raw texts ending exactly at key-open token (no im_end): P1,P2,P3 (A-order), Pin (inside facts)
texts=[];tags4=[]
for x in A.itertuples():
    r=x.response
    m1=re.match(r'(\{\s*"status":\s*"[a-z_]+",\s*")',r)
    m2=re.match(r'(\{\s*"status":\s*"[a-z_]+",\s*"facts":\s*\{[^{}]*\},\s*")',r)
    m3=re.match(r'(\{\s*"status":\s*"[a-z_]+",\s*"facts":\s*\{[^{}]*\},\s*"explanation":\s*"(?:[^"\\]|\\.)*",\s*")',r)
    m4=re.match(r'(\{\s*"status":\s*"[a-z_]+",\s*"facts":\s*\{\s*"[^"]+":\s*[^,]+,\s*")',r)
    for tg,m in [('P1',m1),('P2',m2),('P3',m3),('Pin',m4)]:
        if m: texts.append(chat_text(x.id,m.group(1))); tags4.append((x.id,tg,x.view))
print(len(texts), Counter(t[1] for t in tags4))
print(repr(texts[2][-120:])); print(repr(texts[3][-60:]))
json.dump(texts,open('tf4_texts.json','w')); json.dump(tags4,open('tf4_tags.json','w'))
```