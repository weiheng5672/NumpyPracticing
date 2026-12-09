
import numpy as np
import cupy as cp
import time

sizes = [500, 1000, 2000, 3000, 4000, 5000, 6000, 8000]

loop = 10

print(f"{'N':>6} | {'NumPy':>12} | {'CuPy':>12} | {'Speedup':>10}")
print("-" * 52)

for N in sizes:

    # 產生資料
    A = np.random.rand(N, N).astype(np.float32)
    B = np.random.rand(N, N).astype(np.float32)

    # 複製到 GPU
    A_gpu = cp.asarray(A)
    B_gpu = cp.asarray(B)

    # NumPy 預熱
    C = A @ B

    # CuPy 預熱
    C_gpu = A_gpu @ B_gpu
    cp.cuda.Stream.null.synchronize()

    # NumPy 測試
    start = time.perf_counter()

    for _ in range(loop):
        C = A @ B

    numpy_time = time.perf_counter() - start

    # CuPy 測試
    start = time.perf_counter()

    for _ in range(loop):
        C_gpu = A_gpu @ B_gpu

    cp.cuda.Stream.null.synchronize()
    cupy_time = time.perf_counter() - start

    # 結果
    speedup = numpy_time / cupy_time

    print(
        f"{N:6d} | "
        f"{numpy_time:10.4f}s | "
        f"{cupy_time:10.4f}s | "
        f"{speedup:8.2f}x"
    )

    # 釋放記憶體
    del A, B, A_gpu, B_gpu, C, C_gpu
    cp.get_default_memory_pool().free_all_blocks()
