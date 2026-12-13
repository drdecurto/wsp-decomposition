python
import os, json
base = "$WSP_ROOT/wsp/practice_v2"
work = "$WSP_ROOT/wsp/practice_v2" # placeholder
work = "$WSP_ROOT/wsp/runs"  # check
print(os.path.exists("$WSP_ROOT/wsp/practice_v2/practice.jsonl"))
# find work folder
for p in ["$WSP_ROOT/wsp/runs", "$GROUP/bench"]:
    print(p, os.path.exists(p))
os.system("ls $WSP_ROOT/wsp 2>/dev/null | head")
os.system("ls runs 2>/dev/null | head")
os.system("pwd")
