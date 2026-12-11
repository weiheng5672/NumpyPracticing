
import numpy as np

# 係數矩陣 A
A = np.array([
    [2, 1, 1],
    [1, 3, 2],
    [3, 2, 4]
], dtype=float)

# 常數向量 b
b = np.array([8, 13, 21], dtype=float)

# 求解 Ax = b
x = np.linalg.solve(A, b)

# 顯示結果
print("解：")
print(x)

# 驗證：計算 A @ x 是否等於 b
print("驗證：")
print(A @ x)
