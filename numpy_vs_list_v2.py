
import numpy as np
import time

sizes = [100, 1_000, 10_000, 100_000, 1_000_000]
loop = 100

print(f"{'N':>12} {'NumPy(s)':>12} {'list(s)':>12} {'倍率':>10}")

for N in sizes:
    nd_array = np.random.rand(N)
    py_list = list(nd_array)

    # NumPy
    start = time.perf_counter()
    for _ in range(loop):
        sum_1 = np.sum(nd_array)
    numpy_time = time.perf_counter() - start

    # Python list
    start = time.perf_counter()
    for _ in range(loop):
        sum_2 = sum(py_list)
    list_time = time.perf_counter() - start

    print(
        f"{N:>12,} "
        f"{numpy_time:>12.6f} "
        f"{list_time:>12.6f} "
        f"{list_time/numpy_time:>9.2f}x"
    )
