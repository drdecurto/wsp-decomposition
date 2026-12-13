# Prompt-fix baseline: the same test_eval12 rows with ONE sentence added to the system message, telling the model to
# write null (never "?") for a missing fact. Everything else (ids, gold, user message) unchanged.
import json, sys
src, dst = sys.argv[1], sys.argv[2]
ADD = ' For a missing fact, write JSON null, never "?".'
n = 0
with open(dst, "w") as o:
    for l in open(src):
        r = json.loads(l)
        for m in r["prompt"]:
            if m["role"] == "system":
                m["content"] = m["content"].rstrip() + ADD; n += 1
        o.write(json.dumps(r, ensure_ascii=False) + "\n")
print("rows with system message changed:", n)
