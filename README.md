# Empirical Analysis of Insertion Sort

**Algorithms: Analysis and Design · Mini project (Insertion Sort / Sorting)**

Insertion sort is implemented with counters for **comparisons** and **shifts**, timed for n = 100 to 5,000 on **sorted**, **reverse-sorted** and **random** input, and compared with O(n), O(n²) and merge sort.

## Project structure

```
insertion-sort-analysis/
├── sorting.py          # insertion sort (with counters) and merge sort
├── main.py             # small demo with the lecture examples
├── experiment.py       # timing experiments + plots
├── tests/
│   └── test_sorting.py # unit tests (pytest)
├── results/            # results.csv and plots made by experiment.py
└── requirements.txt
```

## How to run

```bash
pip install -r requirements.txt

python main.py              # demo: [4,3,2,1] -> 6 comparisons, 6 shifts
python main.py 5 2 9 1 7    # try your own numbers
python -m pytest -v         # unit tests
python experiment.py        # re-run the experiments (about 15 seconds)
```

Demo output:

```
Insertion sort (n = 4):
[4, 3, 2, 1]           -> [1, 2, 3, 4]           comparisons:   6   shifts:   6
[1, 2, 3, 4]           -> [1, 2, 3, 4]           comparisons:   3   shifts:   0
[3, 1, 4, 2]           -> [1, 2, 3, 4]           comparisons:   5   shifts:   3
```

## Results

| Case | Comparisons (theory) | Measured at n = 5,000 | Time at n = 5,000 |
|---|---|---|---|
| Sorted (best) | n − 1 → O(n) | 4,999 | 0.37 ms |
| Random (average) | ≈ n²/4 → O(n²) | 6,336,208 | 535 ms |
| Reverse (worst) | n(n−1)/2 → O(n²) | 12,497,500 | 1,003 ms |
| Merge sort (random) | ≈ n log₂ n | 55,212 | 9.4 ms |

![Running time, log-log](results/time_loglog.png)

- **Sorted input** follows the O(n) line: each element needs one comparison and no shifts.
- **Reverse and random input** follow the O(n²) line: 5× more data costs about 27× more time.
- **Random input** costs about half of the worst case, matching n²/4 vs n²/2.
- **Merge sort** is about 57× faster than insertion sort on random data at n = 5,000, but insertion sort wins on already sorted data (0.37 ms vs 7 ms).

The full numbers are in `results/results.csv`, and the one-page summary is `report.pdf`.
