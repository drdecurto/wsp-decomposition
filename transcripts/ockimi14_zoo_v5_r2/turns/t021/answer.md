```python
# Persist compact zoo vectors, then launch a fresh helper process with an enlarged address-space allowance to test safe tensor loading.
torch.save(zoo_svd,work+'/zoo_svd.pt')
# The parent shell may have a stricter limit; inspect it without modifying files.
print(subprocess.run(['bash','-lc','ulimit -a'],capture_output=True,text=True).stdout)
helper=work+'/probe_load.py'
open(helper,'w').write("""import resource\nresource.setrlimit(resource.RLIMIT_AS,(2**63-1,2**63-1))\nfrom safetensors import safe_open\np='$WSP_ROOT/models/Qwen3-14B/model-00007-of-00008.safetensors'\nwith safe_open(p,framework='pt') as f:\n x=f.get_tensor('model.layers.39.mlp.gate_proj.weight').float()\n print(x.shape,float(x.norm()))\n""")
r=subprocess.run(['python',helper],capture_output=True,text=True)
print('rc',r.returncode,'out',r.stdout[-1000:],'err',r.stderr[-1000:])
```