
import numpy as np
import cupy as cp
import time

N = 100_000
loop = 1000

# 生成數據
nd_array = np.random.rand(N)
py_list = list(nd_array)

# 將 NumPy 陣列複製到 GPU
gpu_array = cp.asarray(nd_array)

# 1. NumPy CPU
start_time = time.perf_counter()

for _ in range(loop):
    sum_1 = np.sum(nd_array)

numpy_time = time.perf_counter() - start_time

# 2. Python list CPU
start_time = time.perf_counter()

for _ in range(loop):
    sum_2 = sum(py_list)

list_time = time.perf_counter() - start_time

# 3. CuPy GPU
# 預熱，讓 GPU 完成初始化
cp.sum(gpu_array)
cp.cuda.Stream.null.synchronize()

start_time = time.perf_counter()

for _ in range(loop):
    sum_3 = cp.sum(gpu_array)

# GPU 運算是非同步的，必須等待完成
cp.cuda.Stream.null.synchronize()

cupy_time = time.perf_counter() - start_time

# 輸出結果
print(f"Python list: {list_time:.6f} 秒")
print(f"NumPy CPU:   {numpy_time:.6f} 秒")
print(f"CuPy GPU:    {cupy_time:.6f} 秒")

print(f"NumPy / CuPy: {numpy_time / cupy_time:.2f} 倍")
