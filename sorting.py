"""
Insertion sort with operation counters, plus merge sort for comparison.

Both functions sort a COPY of the input and return:
    (sorted_list, comparisons, shifts)

comparisons  number of times two elements are compared (a[j] > key)
shifts       number of times an element is moved one place to the right
             (merge sort has no shifts; it reports element copies instead)
"""

from typing import List, Sequence, Tuple


def insertion_sort(data: Sequence) -> Tuple[List, int, int]:
    a = list(data)
    comparisons = shifts = 0
    for i in range(1, len(a)):
        key = a[i]
        j = i - 1
        # Move larger elements one step right until key's place is found
        while j >= 0:
            comparisons += 1
            if a[j] > key:
                a[j + 1] = a[j]
                shifts += 1
                j -= 1
            else:
                break
        a[j + 1] = key
    return a, comparisons, shifts


def merge_sort(data: Sequence) -> Tuple[List, int, int]:
    """Top-down merge sort. Third value = number of element copies while merging."""
    a = list(data)
    counter = {"comparisons": 0, "copies": 0}

    def sort(lo, hi):              # sorts a[lo:hi]
        if hi - lo <= 1:
            return
        mid = (lo + hi) // 2
        sort(lo, mid)
        sort(mid, hi)
        left, right = a[lo:mid], a[mid:hi]
        i = j = 0
        k = lo
        while i < len(left) and j < len(right):
            counter["comparisons"] += 1
            if left[i] <= right[j]:      # <= keeps the sort stable
                a[k] = left[i]; i += 1
            else:
                a[k] = right[j]; j += 1
            k += 1
        for rest in (left[i:], right[j:]):
            for x in rest:
                a[k] = x; k += 1
        counter["copies"] += hi - lo

    sort(0, len(a))
    return a, counter["comparisons"], counter["copies"]
