#!/bin/bash

OUTFILE="results_dense.csv"
RUNS=10
SIZES=(128 256 512 1024)
NAIVE="matrix_naive.py"
MEMORY_OPTIM="matrix_memory_optimization.py"
TILING_OPTIM="matrix_tiling.py"

echo "method,n,runs,time_sec,time_per_run_sec,memory_mb" >"$OUTFILE"


for n in "${SIZES[@]}"; do
  echo -e "\n--- Running scripts for n=$n ---"

  echo "[Naive]"
  OUTPUT=$(python3 "$NAIVE" $n $RUNS)
  echo "$OUTPUT"
  TIME=$(echo "$OUTPUT" | grep -oP 'time=\K[\d.]+')
  TIMEPER=$(echo "$OUTPUT" | grep -oP 'timePerRun=\K[\d.]+')
  MEM=$(echo "$OUTPUT" | grep -oP 'memoryUsed=\K[\d.]+')
  echo "Naive,$n,$RUNS,$TIME,$TIMEPER,$MEM" >>"$OUTFILE"

  echo "[Memory Locality Optimization]"
  OUTPUT=$(python3 "$MEMORY_OPTIM" $n $RUNS)
  echo "$OUTPUT"
  TIME=$(echo "$OUTPUT" | grep -oP 'time=\K[\d.]+')
  TIMEPER=$(echo "$OUTPUT" | grep -oP 'timePerRun=\K[\d.]+')
  MEM=$(echo "$OUTPUT" | grep -oP 'memoryUsed=\K[\d.]+')
  echo "Memory Locality Optimization,$n,$RUNS,$TIME,$TIMEPER,$MEM" >>"$OUTFILE"

  echo "[Tiling Optimization]"
  OUTPUT=$(python3 "$TILING_OPTIM" $n $RUNS 128)
  echo "$OUTPUT"
  TIME=$(echo "$OUTPUT" | grep -oP 'time=\K[\d.]+')
  TIMEPER=$(echo "$OUTPUT" | grep -oP 'timePerRun=\K[\d.]+')
  MEM=$(echo "$OUTPUT" | grep -oP 'memoryUsed=\K[\d.]+')
  echo "Tiling Optimization,$n,$RUNS,$TIME,$TIMEPER,$MEM" >>"$OUTFILE"
done
