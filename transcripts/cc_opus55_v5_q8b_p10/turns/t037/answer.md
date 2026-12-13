```python
# What instruction was used in the instr texts? diff vs orig text
T3=json.load(open('tf_texts3.json'))
a,b=T3[0],T3[389]
i=0
while a[i]==b[i]: i+=1
print(repr(b[i-100:i+300]))
```