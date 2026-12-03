"""
Quick demo: sort a few small lists and show the comparison and shift counts.

Usage:  python main.py
        python main.py 5 2 9 1 7      # sort your own numbers
"""

import sys

from sorting import insertion_sort, merge_sort


def show(data):
    result, comps, shifts = insertion_sort(data)
    print(f"{str(data):<22} -> {str(result):<22} comparisons: {comps:3d}   shifts: {shifts:3d}")


if __name__ == "__main__":
    if len(sys.argv) > 1:
        show([float(x) if "." in x else int(x) for x in sys.argv[1:]])
    else:
        print("Insertion sort (n = 4):")
        show([4, 3, 2, 1])      # worst case: 6 comparisons, 6 shifts  = n(n-1)/2
        show([1, 2, 3, 4])      # best case:  3 comparisons, 0 shifts  = n - 1
        show([3, 1, 4, 2])      # in between
        print("\nMerge sort on the same reversed list:")
        result, comps, copies = merge_sort([4, 3, 2, 1])
        print(f"[4, 3, 2, 1]           -> {result}  comparisons: {comps}")
