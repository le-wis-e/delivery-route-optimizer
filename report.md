# Delivery Route Optimizer (BSD 222 Project)

## Overview
Implements efficient sorting and searching for delivery points:
- Sorting: Merge Sort (O(n log n))
- Searching: Binary Search (O(log n))
- Language: Python 3

## Structure
- `src/` — source code
- `report.md` — full project report (pseudocode, analysis)
- `samples/` — sample input and output
- `results/` — performance test outputs

## How to run
```bash
python src/main.py

---

# **2. report.md**
```markdown
# BSD 222 — Project Report
## Delivery Route Optimizer

### Problem
Sort a list of delivery points (integers), support search, analyze performance.

---

## Algorithms
**Sorting:** Merge Sort (stable, O(n log n) worst-case).  
**Search:** Binary Search (requires sorted array, O(log n)).

### Pseudocode: Merge Sort

### Pseudocode: Binary Search

---

## Complexity Analysis
**Merge Sort:** Best/Average/Worst = Θ(n log n). Space = O(n).  
**Binary Search:** Best = Θ(1), Average/Worst = Θ(log n). Space = O(1).

---

## Implementation & Tests
See `src/` for Python code. Sample input in `samples/input_example.txt`. Example outputs in `samples/output_example.txt`. Performance measurements in `results/performance_test_results.txt`.

---

## Performance Evaluation
Tested on input sizes 10 and 1000. Sorting time increases roughly following n log n; searching time increases logarithmically.

---
