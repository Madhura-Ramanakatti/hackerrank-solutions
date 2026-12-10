# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/challenges/np-sum-and-prod/problem?isFullScreen=true
# Problem     Sum and Prod
# Difficulty  Easy
# Subdomain   Numpy
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-10, 08:45 a.m.
# Technique   numpy-axis-reduction
# Time        O(N*M)
# Space       O(N*M)
# Insight     The solution performs a column-wise summation across the first axis followed by a product reduction of the resulting array.
# Interview   Before: "How would you aggregate a 2D array by axis?" After: "I use numpy.sum with axis=0 to collapse rows, then numpy.prod on the result. This approach runs in O(N*M) time and space, efficiently handling the N by M input dimensions provided in the problem statement."
# Pitfalls    (1) Confusing axis 0 (column-wise) with axis 1 (row-wise) operations.  (2) Assuming the input array is already a numpy object before calling list comprehension.  (3) Failing to handle the input dimensions N and M correctly when constructing the array.
# ──────────────────────────────────────────────────

import numpy

n, m = map(int, input().split())

array = numpy.array([list(map(int, input().split())) for _ in range(n)])

print(numpy.prod(numpy.sum(array, axis = 0)))



