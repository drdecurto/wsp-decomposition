#!/usr/bin/env bash
# Login-node loop for one WSP run: drive the programmer turn by turn; keep a node job alive while requests are pending.
# usage: nohup setsid bash wsp_loop.sh <run dir> <model dir> > <run>/loop.log 2>&1 &
RUN=$1; MODEL=$2; S=${WSP_ROOT}; W=$S/wsp; PY=/usr/bin/python3
mkdir -p $W/logs
job_alive() { [ -f $RUN/job_id ] && squeue -h -j $(cat $RUN/job_id) 2>/dev/null | grep -q .; }
quick=0
ensure_job() {
  job_alive && return
  # count a quick failure only if a job we actually submitted ended within 10 min of submission
  if [ -f $RUN/job_id ] && [ -f $RUN/job_submitted ] && [ $(( $(date +%s) - $(cat $RUN/job_submitted) )) -lt 600 ]; then
    quick=$((quick+1)); [ $quick -ge 3 ] && { echo "$(date +%T) 3 node jobs ended within 10 min of submission: stopping (see $W/logs)"; touch $RUN/STOP; exit 1; }
  fi
  J=$(sbatch --parsable --export=ALL,RUN=$RUN,MODEL=$MODEL $W/h/wsp_node.sbatch 2>/dev/null) || return 0
  echo $J > $RUN/job_id; date +%s > $RUN/job_submitted; echo "$(date +%T) submitted node job $J"
}
echo "$(date) loop start $RUN"
fails=0
while true; do
  [ -f $RUN/STOP ] && { echo "$(date +%T) STOP file"; break; }
  out=$($PY $W/h/driver.py step --run $RUN 2>&1 | tail -1)
  case "$out" in
    DONE|FINAL) echo "$(date +%T) $out"; [ "$out" = FINAL ] && touch $RUN/STOP; break ;;
    WAIT) ensure_job; sleep 20 ;;
    AWAIT) sleep 10 ;;
    REQ) echo "$(date +%T) turn -> request"; ensure_job; fails=0 ;;
    NOBLOCK|MULTIBLOCK|FEEDBACK) echo "$(date +%T) $out"; fails=0 ;;
    ERROR*) echo "$(date +%T) $out"; fails=$((fails+1)); [ $fails -ge 5 ] && { echo "too many errors; stopping"; break; }; sleep 120 ;;
    *) echo "$(date +%T) unexpected: $out"; sleep 30 ;;
  esac
done
touch $RUN/STOP
echo "$(date) loop end"
