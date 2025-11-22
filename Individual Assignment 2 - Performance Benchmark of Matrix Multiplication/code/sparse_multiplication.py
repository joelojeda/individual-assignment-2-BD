import sys
import time
import os
import psutil

import numpy as np
from scipy.sparse import random as sparse_random, csr_matrix


def rand_sparse_matrix(n, density):
    M = sparse_random(
        n,
        n,
        density=density,
        format="csr",
        dtype=np.float64,
        data_rvs=np.random.rand
    )
    return M


def main():
    if len(sys.argv) < 3:
        print("Usage: python matrix_naive.py <n> <runs> [density]")
        sys.exit(1)

    n = int(sys.argv[1])
    runs = int(sys.argv[2])

    if len(sys.argv) >= 4:
        density = float(sys.argv[3])
    else:
        density = 1e-4

    process = psutil.Process(os.getpid())
    memory_start = process.memory_info().rss

    a = rand_sparse_matrix(n, density)
    b = rand_sparse_matrix(n, density)

    memory_stop = process.memory_info().rss

    nnz_a = a.nnz
    total_elements = n * n
    sparsity = 1.0 - (nnz_a / total_elements)

    time_start = time.time()

    c = None
    for _ in range(runs):
        c = a @ b

    time_stop = time.time()

    memory_diff = (memory_stop - memory_start) / (1024 * 1024)
    time_diff = time_stop - time_start

    print(
        f"PythonSparse: n={n}, runs={runs}, density={density}, "
        f"time={time_diff:.6f}s, timePerRun={time_diff/runs:.6f}s, "
        f"memoryUsed={memory_diff:.2f}MB, nnz={nnz_a}, sparsity={sparsity:.8f}"
    )


if __name__ == "__main__":
    main()
