```python
work = "$WSP_ROOT/wsp/runs/ink2zoo_v6_q8b_p10/work"
for c in ["code_46.py","code_47.py","code_48.py"]:
    print("="*30, c)
    print(open(work + "/.kq/" + c).read())
```