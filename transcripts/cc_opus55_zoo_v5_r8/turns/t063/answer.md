```python
# cwd is the work folder; restore W and summarize the last passes + notes
W=WORK
fs=sorted(glob.glob(W+'/gen_*'),key=os.path.getmtime)
print([os.path.basename(f) for f in fs])
print(os.listdir(W))
print(open(W+'/notes.md').read()[-2000:])
```