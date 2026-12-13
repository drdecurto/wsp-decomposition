```python
# key inside files is 't'; use filename for tensor name
for f in os.listdir('best_2'):
    k=f[:-len('.safetensors')]; v=load_file('best_2/'+f)['t']; save_edit(k, v.float())
ok=all(torch.equal(load(f[:-12]), load_file('best_2/'+f)['t'].float()) for f in os.listdir('best_2'))
open('notes.md','a').write("\n## pass9: A+B+C on tc512 = 0.744 vs A+B 0.748 (fmt fails 5->2 but more wrong answers). C DROPPED; reverted to A+B (best_2) = FINAL.\n")
print(edited(), ok)
```