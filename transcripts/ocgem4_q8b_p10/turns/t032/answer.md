```python
# Check parent directory and contents of files in work_dir
print("Parent dir:", os.listdir("runs/ocgem4_q8b_p10"))
for fn in os.listdir(work_dir):
    p = os.path.join(work_dir, fn)
    if os.path.isfile(p):
        print(fn, os.path.getsize(p))
```