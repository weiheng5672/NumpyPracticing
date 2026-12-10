
import numpy as np
import time

N = 200
loop = 3

A = np.random.rand(N, N).tolist()
B = np.random.rand(N, N).tolist()

# Python list 矩陣乘法
start = time.perf_counter()

for _ in range(loop):
    C_list = [[0.0] * N for _ in range(N)]

    for i in range(N):
        for j in range(N):
            for k in range(N):
                C_list[i][j] += A[i][k] * B[k][j]

list_time = time.perf_counter() - start

# NumPy 矩陣乘法
A_np = np.array(A)
B_np = np.array(B)

start = time.perf_counter()

for _ in range(loop):
    C_np = A_np @ B_np

numpy_time = time.perf_counter() - start

print(f"Python list: {list_time:.6f} 秒")
print(f"NumPy:       {numpy_time:.6f} 秒")
print(f"Speedup:     {list_time/numpy_time:.2f}x")

print("結果是否一致:", np.allclose(C_list, C_np))
