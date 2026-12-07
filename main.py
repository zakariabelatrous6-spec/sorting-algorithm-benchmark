import random
import time
import matplotlib.pyplot as plt


# 1. Bubble Sort
def bubble_sort(arr):
    arr = arr.copy()
    n = len(arr)

    for i in range(n):
        swapped = False

        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True

        if not swapped:
            break

    return arr


# 2. Merge Sort
def merge_sort(arr):
    if len(arr) <= 1:
        return arr

    mid = len(arr) // 2

    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])

    return merge(left, right)


def merge(left, right):
    result = []
    i = 0
    j = 0

    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    result.extend(left[i:])
    result.extend(right[j:])

    return result


# 3. Quick Sort
def quick_sort(arr):
    if len(arr) <= 1:
        return arr

    pivot = arr[len(arr) // 2]

    left = [x for x in arr if x < pivot]
    middle = [x for x in arr if x == pivot]
    right = [x for x in arr if x > pivot]

    return quick_sort(left) + middle + quick_sort(right)

# 4. Benchmarking

algorithms = {
    "Bubble Sort": bubble_sort,
    "Merge Sort": merge_sort,
    "Quick Sort": quick_sort
}

dataset_sizes = [100, 500, 1000, 2000, 5000]

results = {
    name: [] for name in algorithms
}

for size in dataset_sizes:
    print(f"\nTesting dataset size: {size}")

    data = [random.randint(0, 10000) for _ in range(size)]

    for name, algorithm in algorithms.items():
        start_time = time.perf_counter()

        sorted_data = algorithm(data)

        end_time = time.perf_counter()

        elapsed_time = end_time - start_time

        results[name].append(elapsed_time)

        print(f"{name}: {elapsed_time:.6f} seconds")

        assert sorted_data == sorted(data), f"{name} produced incorrect output!"

print("\nAll algorithms passed the correctness checks.")

# 5. Visualise benchmark results

# Graph 1: All three algorithms

plt.figure(figsize=(10, 6))

for name, times in results.items():
    times_ms = [t * 1000 for t in times]

    plt.plot(
        dataset_sizes,
        times_ms,
        marker="o",
        linewidth=2,
        label=name
    )

plt.title("Sorting Algorithm Performance - All Algorithms")
plt.xlabel("Dataset Size (Elements)")
plt.ylabel("Execution Time (Milliseconds)")

plt.xticks(dataset_sizes)
plt.legend()
plt.grid(True, alpha=0.5)
plt.tight_layout()

plt.savefig("sorting_all_algorithms.png", dpi=300)
plt.show()
plt.close()


# Graph 2: Merge Sort vs Quick Sort

plt.figure(figsize=(10, 6))

for name in ["Merge Sort", "Quick Sort"]:
    times_ms = [t * 1000 for t in results[name]]

    plt.plot(
        dataset_sizes,
        times_ms,
        marker="o",
        linewidth=2,
        markersize=8,
        label=name
    )

plt.title("Merge Sort vs Quick Sort - Performance Comparison")
plt.xlabel("Dataset Size (Elements)")
plt.ylabel("Execution Time (Milliseconds)")

plt.xticks(dataset_sizes)
plt.legend()
plt.grid(True, alpha=0.5)
plt.tight_layout()

plt.savefig("sorting_efficient_algorithms.png", dpi=300)
plt.show()
plt.close()