#!/usr/bin/env bash
#SBATCH --job-name=wsp-evprompt
#SBATCH --account=ACCOUNT
#SBATCH --qos=QOS
#SBATCH --partition=acc
#SBATCH --nodes=1
#SBATCH --ntasks=1
#SBATCH --cpus-per-task=80
#SBATCH --gres=gpu:4
#SBATCH --time=01:00:00
#SBATCH 
#SBATCH --output=${WSP_ROOT}/wsp/logs/%x-%j.out
# Original Qwen3-8B on test_eval12 with the prompt-fix system message (same pipeline as eval_edit.sh); compared with
# the cached original report. usage: sbatch --export=ALL,INPUTS=<jsonl>,TAG=<name>[,RUN=<edit run dir>] eval_prompt.sh
set -u
S=${WSP_ROOT}; W=$S/wsp; V=$S/envs/vllm32/bin; D=$S/data/contrast13m_200; E=$W/eval; M=${MODEL:-$S/models/Qwen3-8B}
unset PYTHONPATH PYTHONUSERBASE TRANSFORMERS_CACHE
export HF_HOME=$S/hf_home HF_HUB_OFFLINE=1 TRANSFORMERS_OFFLINE=1 NUMEXPR_MAX_THREADS=64 VLLM_CACHE_ROOT=$S/vllm_cache CF_API_TIMEOUT=600
echo '{"chat_template_kwargs":{"enable_thinking":false}}' > $E/api_extra.json
CK=$M
if [ -n "${RUN:-}" ]; then $V/python - <<PY
import sys; sys.path.insert(0, "$W/h")
from pathlib import Path
import node
names, key = node.edit_state(Path("$RUN/work")); node.build_edited_ckpt(Path("$RUN"), Path("$M"), Path("$RUN/work"), key)
PY
CK=$RUN/ckpt_edited; fi
for g in 0 1; do CUDA_VISIBLE_DEVICES=$g $V/vllm serve $CK --served-model-name m --port 870$g --max-model-len 6144 --gpu-memory-utilization 0.85 --seed 0 > $E/serve_${TAG}_$g.log 2>&1 & done
for i in $(seq 1 120); do ok=1; for g in 0 1; do curl -s localhost:870$g/v1/models | grep -q '"id"' || ok=0; done; [ $ok = 1 ] && break; sleep 10; done
source ~/probeforge/slurm/environment.sh >/dev/null 2>&1; cd ~/probeforge
python - <<PY
import json
ids=[json.loads(l)["id"] for l in open("$INPUTS")]
for k in range(16): json.dump(ids[k::16], open(f"$E/shard{k}.json","w"))
PY
PIDS=""
for k in $(seq 0 15); do rm -f $E/test_$TAG.s$k.jsonl $E/test_$TAG.s$k.jsonl.manifest.json
  contrastforge collect --backend api --base-url http://localhost:870$((k%2))/v1 --model m --inputs $INPUTS --only-ids $E/shard$k.json --out $E/test_$TAG.s$k.jsonl --budgets 512 --samples 1 --api-extra $E/api_extra.json > $E/test_$TAG.s$k.log 2>&1 & PIDS="$PIDS $!"; done
wait $PIDS; pkill -f "vllm serve" || true
cat $E/test_$TAG.s*.jsonl > $E/test_$TAG.jsonl; cp $E/test_$TAG.s0.jsonl.manifest.json $E/test_$TAG.jsonl.manifest.json
contrastforge evaluate --inputs $D/test_eval12.jsonl --rollouts $E/test_$TAG.jsonl --out $E/report12_$TAG.json > /dev/null
contrastforge compare --reports $E/report12_$(basename $M)_orig.json $E/report12_$TAG.json --out $E/cmp_$TAG.json > /dev/null
python - <<PY
import json
b=json.load(open("$E/report12_$TAG.json"))["budgets"]["512"]
print(f"RES $TAG pass@1={b['pass_at_1']:.3f} tok={b['mean_completion_tokens']:.0f}")
print("   view", {k: round(v, 3) for k, v in b["per_view"].items()})
for x in json.load(open("$E/cmp_$TAG.json"))["comparisons"]:
    print("CMP", round(x["mean_paired_group_difference"], 3), [round(v, 3) for v in x["paired_ci95"]])
PY
echo "EVAL DONE $(date)"
