import sys
import time
import random
import os
import psutil


def transpose(M):
    n = len(M)
    return [[M[j][i] for j in range(n)] for i in range(n)]

def init_matrix_zero(n):
    return [[0.0 for _ in range(n)] for _ in range(n)]

def set_matrix_zero(M):
    n = len(M)
    for i in range(n):
        for j in range(n):
            M[i][j] = 0.0

def rand_matrix(M):
    n = len(M)
    for i in range(n):
        for j in range(n):
            M[i][j] = random.random()

def mult_matrix(a, b, c, BLOCK=32):
    n = len(a)
    bT = transpose(b)

    for ii in range(0, n, BLOCK):
        for jj in range(0, n, BLOCK):
            for kk in range(0, n, BLOCK):

                for i in range(ii, min(ii + BLOCK, n)):
                    ai = a[i]
                    ci = c[i]

                    for j in range(jj, min(jj + BLOCK, n)):
                        bTj = bT[j]
                        s = ci[j]

                        for k in range(kk, min(kk + BLOCK, n)):
                            s += ai[k] * bTj[k]

                        ci[j] = s

def mult_naive(a, b, c):
    n = len(a)
    for i in range(n):
        for j in range(n):
            for k in range(n):
                c[i][j] += a[i][k] * b[k][j]




def main():
    if len(sys.argv) < 3:
        print("Usage: python matrix_naive.py <n> <runs>")
        sys.exit(1)

    n = int(sys.argv[1])
    runs = int(sys.argv[2])
    block_size = int(sys.argv[3])

    process = psutil.Process(os.getpid())
    memory_start = process.memory_info().rss

    a = init_matrix_zero(n)
    b = init_matrix_zero(n)
    c = init_matrix_zero(n)

    memory_stop = process.memory_info().rss

    time_start = time.time()

    for _ in range(runs):
        rand_matrix(a)
        rand_matrix(b)
        set_matrix_zero(c)
        mult_matrix(a, b, c, block_size)

    time_stop = time.time()

    memory_diff = (memory_stop - memory_start) / (1024 * 1024)
    time_diff = time_stop - time_start

    print(f"Python: n={n}, runs={runs}, time={time_diff:.3f}s, "
          f"timePerRun={time_diff/runs:.3f}s, memoryUsed={memory_diff:.2f}MB")

if __name__ == "__main__":
    main()
