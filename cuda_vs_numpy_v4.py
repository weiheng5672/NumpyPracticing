
import numpy as np
import cupy as cp
import time
import statistics

sizes = [500, 1000, 2000, 3000, 4000, 5000, 6000, 8000]

loop = 10
trials = 5

print(f"{'N':>6} | {'NumPy':>12} | {'CuPy':>12} | {'Speedup':>10}")
print("-" * 52)

for N in sizes:

    A = np.random.rand(N, N).astype(np.float32)
    B = np.random.rand(N, N).astype(np.float32)

    A_gpu = cp.asarray(A)
    B_gpu = cp.asarray(B)

    # 預熱
    C = A @ B
    C_gpu = A_gpu @ B_gpu
    cp.cuda.Stream.null.synchronize()

    numpy_times = []
    cupy_times = []

    for _ in range(trials):

        # NumPy
        start = time.perf_counter()

        for _ in range(loop):
            C = A @ B

        numpy_times.append(time.perf_counter() - start)

        # CuPy
        start = time.perf_counter()

        for _ in range(loop):
            C_gpu = A_gpu @ B_gpu

        cp.cuda.Stream.null.synchronize()
        cupy_times.append(time.perf_counter() - start)

    numpy_time = statistics.median(numpy_times)
    cupy_time = statistics.median(cupy_times)

    speedup = numpy_time / cupy_time

    print(
        f"{N:6d} | "
        f"{numpy_time:10.4f}s | "
        f"{cupy_time:10.4f}s | "
        f"{speedup:8.2f}x"
    )

    del A, B, A_gpu, B_gpu, C, C_gpu
    cp.get_default_memory_pool().free_all_blocks()
