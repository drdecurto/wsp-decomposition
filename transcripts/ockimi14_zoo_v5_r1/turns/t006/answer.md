```python
# Locate the shared work directory (forward outputs use the absolute wsp path).
print('cwd',os.getcwd(),'relative work',os.path.abspath(work),os.path.exists(work))
root='$WSP_ROOT/wsp'
print('root runs',glob.glob(root+'/runs/*'))
print('root work files',glob.glob(root+'/runs/ockimi14_zoo_v5_r1/work/*')[:20])
print('relative files',glob.glob(work+'/*')[:20])
```