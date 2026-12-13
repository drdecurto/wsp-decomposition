#!/usr/bin/env bash
#SBATCH --job-name=wsp-mgsmev
#SBATCH --account=ACCOUNT
#SBATCH --qos=QOS
#SBATCH --partition=acc
#SBATCH --nodes=1
#SBATCH --ntasks=1
#SBATCH --cpus-per-task=80
#SBATCH --gres=gpu:4
#SBATCH --time=00:50:00
#SBATCH 
#SBATCH --output=${WSP_ROOT}/wsp/logs/%x-%j.out
# MGSM held-out (1,100 prompts): original (cached per prompt variant) vs edited.
# usage: sbatch --export=ALL,TAG=<name>[,RUN=<dir with work/edited>][,PF=1 (prompt fix)] mgsm_eval_edit.sh
set -u
S=${WSP_ROOT}; W=$S/wsp; V=$S/envs/vllm32/bin; O=$S/data/mgsm; E=$W/eval_mgsm; M=$S/models/Qwen3-8B; mkdir -p $E
unset PYTHONPATH PYTHONUSERBASE TRANSFORMERS_CACHE; export HF_HOME=$S/hf_home HF_HUB_OFFLINE=1 TRANSFORMERS_OFFLINE=1 VLLM_CACHE_ROOT=$S/vllm_cache CF_API_TIMEOUT=600
SUF=""; OT=orig; [ "${PF:-0}" = 1 ] && { SUF=$(cat $W/h/mgsm_promptfix.txt); OT=orig_pf; }
serve() { CUDA_VISIBLE_DEVICES=$1 $V/vllm serve $2 --served-model-name $3 --port $4 --max-model-len 6144 --gpu-memory-utilization 0.85 --seed 0 > $E/serve_${3}_$SLURM_JOB_ID.log 2>&1 & }
need_o=1; [ -s $E/test_$OT.jsonl ] && need_o=0
[ $need_o = 1 ] && serve 0 $M orig 8700
if [ -n "${RUN:-}" ]; then
  $V/python - <<PY
import sys; sys.path.insert(0, "$W/h")
from pathlib import Path
import node
names, key = node.edit_state(Path("$RUN/work")); print("edited tensors:", names)
node.build_edited_ckpt(Path("$RUN"), Path("$M"), Path("$RUN/work"), key)
PY
  serve 1 $RUN/ckpt_edited edit 8701
fi
for i in $(seq 1 120); do ok=1; [ $need_o = 1 ] && { curl -s localhost:8700/v1/models | grep -q orig || ok=0; }; [ -n "${RUN:-}" ] && { curl -s localhost:8701/v1/models | grep -q edit || ok=0; }; [ $ok = 1 ] && break; sleep 10; done
source ~/probeforge/slurm/environment.sh >/dev/null 2>&1
P=""; [ $need_o = 1 ] && { python $W/h/mgsm_eval.py 8700 orig $O/test.jsonl $E/test_$OT.jsonl "$SUF" > $E/test_$OT.log 2>&1 & P="$P $!"; }
[ -n "${RUN:-}" ] && { python $W/h/mgsm_eval.py 8701 edit $O/test.jsonl $E/test_$TAG.jsonl "$SUF" > $E/test_$TAG.log 2>&1 & P="$P $!"; }
wait $P; pkill -f "vllm serve" || true
cat $E/test_$OT.log $E/test_$TAG.log 2>/dev/null | grep -A2 "^test"
cd $E; $V/python $W/h/pairscore.py test_orig.jsonl:$O/test.jsonl test_$OT.jsonl:$O/test.jsonl $( [ -n "${RUN:-}" ] && echo test_$TAG.jsonl:$O/test.jsonl )
echo "MGSM EVAL DONE $(date)"
