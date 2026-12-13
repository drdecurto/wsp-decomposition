```python
# print full code_229.py and code_231.py to reuse probe construction logic exactly
K='$GROUP/user/cf/wsp/runs/ocglm53_q8b_p10/work/.kq'.replace('user','user')
s=open(K+'/code_229.py', errors='ignore').read()
print(s[1500:5210])
print('====================== 231')
s2=open(K+'/code_231.py', errors='ignore').read()
print(s2[:4112])
```