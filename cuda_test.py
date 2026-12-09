import cupy as cp

print("CuPy version:", cp.__version__)
print("GPU:", cp.cuda.runtime.getDeviceProperties(0)["name"])
print("CUDA runtime:", cp.cuda.runtime.runtimeGetVersion())

x = cp.random.rand(10_000_000)
print("Sum:", cp.sum(x))