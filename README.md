# Sorting Algorithm Benchmark

A Python project comparing the performance of three fundamental sorting algorithms: Bubble Sort, Merge Sort and Quick Sort.

## Project Overview

The purpose of this project was to investigate how different sorting algorithms perform when processing datasets of increasing sizes.

Each algorithm was implemented in Python and tested against identical randomly generated datasets. Execution times were measured and visualised using Matplotlib.

## Algorithms Implemented

| Algorithm | Approach | Average Time Complexity |
|---|---|---|
| Bubble Sort | Repeatedly compares and swaps adjacent elements | O(n²) |
| Merge Sort | Divides the dataset into smaller sections before merging them in order | O(n log n) |
| Quick Sort | Partitions the dataset around a pivot and recursively sorts each section | O(n log n) |

Quick Sort has a worst-case complexity of O(n²).

## Benchmark Methodology

The algorithms were tested using randomly generated integer datasets of the following sizes:

- 100 elements
- 500 elements
- 1,000 elements
- 2,000 elements
- 5,000 elements

Execution time was measured using Python's `time.perf_counter()`.

Each algorithm's output was also checked against Python's built-in `sorted()` function to verify correctness.

## Results

At 5,000 elements, the measured execution times were:

| Algorithm | Execution Time |
|---|---:|
| Bubble Sort | 0.736066 seconds |
| Merge Sort | 0.005357 seconds |
| Quick Sort | 0.004428 seconds |

Quick Sort was approximately 166 times faster than Bubble Sort in this particular run.

It was also approximately 17.3% faster than Merge Sort in that run.

## Visualisations

The project generates two performance graphs:

1. `sorting_all_algorithms.png` — comparison of all three algorithms.
2. `sorting_efficient_algorithms.png` — additional performance comparison.

## Technologies Used

- Python
- Matplotlib
- Random
- Time

## Key Learning Outcomes

Through this project, I explored:

- Algorithm design and implementation.
- Big O notation and computational complexity.
- Recursion and divide-and-conquer strategies.
- Empirical performance benchmarking.
- Data visualisation and algorithm scalability.

## Running the Project

Install the dependency:

```bash
python -m pip install matplotlib
```

Run the benchmark:

```bash
python main.py
```

The programme executes the algorithms, verifies their outputs, measures execution times and generates the performance graphs.

## Conclusion

This experiment demonstrated how algorithms solving the same problem can have substantially different performance characteristics. It highlighted the importance of algorithmic efficiency, particularly when working with larger datasets.