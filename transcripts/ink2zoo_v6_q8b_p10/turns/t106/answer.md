```python
work = "$WSP_ROOT/wsp/runs/ink2zoo_v6_q8b_p10/work"
for c in ["code_49.py","code_50.py","code_51.py","code_52.py"]:
    print("="*30, c)
    print(open(work + "/.kq/" + c).read())
```