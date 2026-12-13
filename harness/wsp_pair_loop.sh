#!/usr/bin/env bash
# Drive two WSP runs (one driver loop each) that share one paired node job (wsp_pair.sbatch).
# usage: wsp_pair_loop.sh RUN1 RUN2 MODEL
RUN1=$1; RUN2=$2; MODEL=$3; S=${WSP_ROOT}; W=$S/wsp; PY=/usr/bin/python3; JF=$RUN1/pair_job_id
drive() { local R=$1 n=$(basename $1) fails=0
  while [ ! -f $R/STOP ]; do
    out=$($PY $W/h/driver.py step --run $R 2>&1 | tail -1)
    case "$out" in
      DONE|FINAL) echo "$(date +%T) $n $out"; touch $R/STOP ;;
      WAIT) touch $R/need_node; sleep 10 ;;
      AWAIT) sleep 10 ;;
      REQ) echo "$(date +%T) $n turn -> request"; touch $R/need_node; fails=0 ;;
      NOBLOCK|MULTIBLOCK|FEEDBACK) echo "$(date +%T) $n $out" ;;
      ERROR*) echo "$(date +%T) $n $out"; fails=$((fails+1)); [ $fails -ge 5 ] && { echo "$n: too many errors, stopping"; touch $R/STOP; }; sleep 60 ;;
      *) echo "$(date +%T) $n unexpected: $out"; sleep 20 ;;
    esac
  done; echo "$(date +%T) $n driver loop end"; }
job_alive() { [ -f $JF ] && squeue -h -j $(cat $JF) 2>/dev/null | grep -q .; }
echo "$(date) pair loop start $RUN1 $RUN2"
drive $RUN1 & P1=$!
drive $RUN2 & P2=$!
while kill -0 $P1 2>/dev/null || kill -0 $P2 2>/dev/null; do
  if { [ -f $RUN1/need_node ] && [ ! -f $RUN1/STOP ]; } || { [ -f $RUN2/need_node ] && [ ! -f $RUN2/STOP ]; }; then
    if ! job_alive; then
      J=$(sbatch --parsable --export=ALL,RUN1=$RUN1,RUN2=$RUN2,MODEL=$MODEL $W/h/wsp_pair.sbatch 2>/dev/null) && { echo $J > $JF; echo "$(date +%T) submitted pair job $J"; }
    fi
    rm -f $RUN1/need_node $RUN2/need_node
  fi
  sleep 15
done
echo "$(date) pair loop end"
