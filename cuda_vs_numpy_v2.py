
import numpy as np
import cupy as cp
import time

N = 3000
loop = 10

# 產生矩陣
A = np.random.rand(N, N).astype(np.float32)
B = np.random.rand(N, N).astype(np.float32)

# 複製到 GPU
A_gpu = cp.asarray(A)
B_gpu = cp.asarray(B)

# -------------------------
# NumPy CPU
# -------------------------

# 預熱
C = A @ B

start_time = time.perf_counter()

for _ in range(loop):
    C = A @ B

numpy_time = time.perf_counter() - start_time

# -------------------------
# CuPy GPU
# -------------------------

# 預熱，初始化 CUDA 運算
C_gpu = A_gpu @ B_gpu
cp.cuda.Stream.null.synchronize()

start_time = time.perf_counter()

for _ in range(loop):
    C_gpu = A_gpu @ B_gpu

# 等待 GPU 完成
cp.cuda.Stream.null.synchronize()

cupy_time = time.perf_counter() - start_time

# -------------------------
# 結果
# -------------------------

print(f"矩陣大小: {N} x {N}")
print(f"重複次數: {loop}")

print(f"NumPy CPU: {numpy_time:.6f} 秒")
print(f"CuPy GPU:  {cupy_time:.6f} 秒")

print(f"GPU 加速倍率: {numpy_time / cupy_time:.2f} 倍")

# 驗證計算結果
print("結果是否接近:",
      np.allclose(C, cp.asnumpy(C_gpu), rtol=1e-3, atol=1e-3))
