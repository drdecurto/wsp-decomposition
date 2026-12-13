```python
# List uppercase/private loader state safely and restore its read-only model-file index.
print('private globals',[(k,str(v)[:250]) for k,v in list(load_original.__globals__.items()) if k.startswith('_') and k not in ['__builtins__','__warningregistry__']])
print('save private',[(k,str(v)[:200]) for k,v in list(save_edit.__globals__.items()) if k in ['_ED','_MAXT','_FORBID','_MODE']])
```