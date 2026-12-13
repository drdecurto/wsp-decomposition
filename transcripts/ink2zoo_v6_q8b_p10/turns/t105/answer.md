```python
work = "$WSP_ROOT/wsp/runs/ink2zoo_v6_q8b_p10/work"
for c in ["code_41.py","code_44.py","code_45.py"]:
    print("="*30, c)
    print(open(work + "/.kq/" + c).read())
```