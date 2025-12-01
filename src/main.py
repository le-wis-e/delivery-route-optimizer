from merge_sort import merge_sort
from binary_search import binary_search
import time
import random
import os

def run_demo():
    delivery_points = [45, 12, 89, 33, 57, 10, 41, 72, 20, 66]
    print("Original List:", delivery_points)

    # Sort
    sorted_points = merge_sort(delivery_points)
    print("Sorted List:", sorted_points)

    # Search
    target = 41
    idx = binary_search(sorted_points, target)
    print(f"Search for {target}: Found at index {idx}")

def performance_test():
    # reproducible tests
    small_data = random.sample(range(1, 200), 10)
    large_data = random.sample(range(1, 100000), 1000)

    # time small
    t0 = time.perf_counter()
    merge_sort(small_data)
    t1 = time.perf_counter()
    small_time = t1 - t0

    # time large
    t0 = time.perf_counter()
    merge_sort(large_data)
    t1 = time.perf_counter()
    large_time = t1 - t0

    # save results
    os.makedirs("results", exist_ok=True)
    with open("results/performance_test_results.txt", "w") as f:
        f.write(f"10 items: {small_time:.6f} seconds\n")
        f.write(f"1000 items: {large_time:.6f} seconds\n")
    print("Performance results saved to results/performance_test_results.txt")
    print(f"10 items: {small_time:.6f} s | 1000 items: {large_time:.6f} s")

def save_samples():
    os.makedirs("samples", exist_ok=True)
    sample_input = [45, 12, 89, 33, 57, 10, 41, 72, 20, 66]
    with open("samples/input_example.txt", "w") as f:
        f.write(" ".join(map(str, sample_input)))
    sorted_points = merge_sort(sample_input)
    with open("samples/output_example.txt", "w") as f:
        f.write(" ".join(map(str, sorted_points)))

if __name__ == "__main__":
    run_demo()
    save_samples()
    performance_test()
