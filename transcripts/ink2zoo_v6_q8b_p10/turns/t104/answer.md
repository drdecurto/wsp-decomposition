```python
work = "$WSP_ROOT/wsp/runs/ink2zoo_v6_q8b_p10/work"
for c in ["code_34.py","code_36.py","code_37.py"]:
    print("="*30, c)
    print(open(work + "/.kq/" + c).read())
```