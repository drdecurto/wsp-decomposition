```python
# Hypothesis: the hidden .kq folder may contain queued forward-pass definitions or logs that reveal prior analysis intent; inspect it and write initial notes.
import pathlib, json, os

WORK = pathlib.Path("$WSP_ROOT/wsp/runs/ocqwen38max_q8b_p10/work")
kq = WORK/".kq"
for p in sorted(kq.rglob("*")):
    if p.is_file():
        print(p, p.stat().st_size)
        try:
            txt = p.read_text()
            print(txt[:1000])
        except Exception as e:
            print("binary?", e)
        print("---")
```