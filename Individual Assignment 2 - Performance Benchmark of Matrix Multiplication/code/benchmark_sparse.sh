#!/bin/bash

OUTFILE="results_sparse.csv"
RUNS=10
SIZES=(1024 2048 4096 8192 16384)
DENSITIES=(1e-5 1e-4 1e-3 1e-2)
SCRIPT="sparse_multiplication.py"

echo "n,runs,density,time_sec,time_per_run_sec,memory_mb,nnz,sparsity" > "$OUTFILE"

for n in "${SIZES[@]}"; do
  for density in "${DENSITIES[@]}"; do
    echo -e "\n--- Running n=$n, density=$density ---"

    OUTPUT=$(python3 "$SCRIPT" "$n" "$RUNS" "$density")
    echo "$OUTPUT"

    SPARSE_LINE=$(echo "$OUTPUT" | grep "PythonSparse")

    TIME=$(echo "$SPARSE_LINE"     | grep -oP 'time=\K[\d.]+')
    TIMEPER=$(echo "$SPARSE_LINE"  | grep -oP 'timePerRun=\K[\d.]+')
    MEM=$(echo "$SPARSE_LINE"      | grep -oP 'memoryUsed=\K[\d.]+')
    DENS=$(echo "$SPARSE_LINE"     | grep -oP 'density=\K[\deE.-]+')
    NNZ=$(echo "$SPARSE_LINE"      | grep -oP 'nnz=\K[0-9]+')
    SPARSITY=$(echo "$SPARSE_LINE" | grep -oP 'sparsity=\K[\d.]+')

    echo "$n,$RUNS,$DENS,$TIME,$TIMEPER,$MEM,$NNZ,$SPARSITY" >> "$OUTFILE"
  done
done
