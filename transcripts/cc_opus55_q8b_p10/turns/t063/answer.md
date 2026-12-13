The kernel's working directory is already the work folder, so my relative `W` pointed at a nested copy. I'll list the real folder.

```python
# cwd is the work folder; list it and the nested dir
print(sorted(os.listdir('.')))
print(sorted(os.listdir(W)))
```