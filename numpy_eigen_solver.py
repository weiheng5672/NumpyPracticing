import numpy as np

# 1. 定義方陣 A
A = np.array([
    [4, 1, 2],
    [1, 3, 0],
    [2, 0, 5]
], dtype=float)

# 2. 求解特徵值 (eigenvalues) 與特徵向量 (eigenvectors)
# 注意：eigenvectors 的每一「行 (column)」才是對應的特徵向量
eigenvalues, eigenvectors = np.linalg.eig(A)

# 3. 顯示結果
print("特徵值 (λ)：")
print(eigenvalues)

print("\n特徵向量矩陣 V (每一行代表一個特徵向量)：")
print(eigenvectors)

# 4. 驗證：逐一檢查 A @ v 是否等於 λ * v
print("\n驗證 (檢查 A @ v - λ * v 是否趨近於 0)：")
for i in range(len(eigenvalues)):
    lam = eigenvalues[i]
    v = eigenvectors[:, i]  # 取出第 i 行作為特徵向量

    left_side = A @ v
    right_side = lam * v

    print(f"--- 第 {i + 1} 組 (λ = {lam:.4f}) ---")
    print("A @ v :", left_side)
    print("λ * v :", right_side)
    print("是否相等：", np.allclose(left_side, right_side))