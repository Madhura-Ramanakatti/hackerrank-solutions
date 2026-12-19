# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/challenges/np-transpose-and-flatten/problem?isFullScreen=true
# Problem     Transpose and Flatten
# Difficulty  Easy
# Subdomain   Numpy
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-19, 09:48 p.m.
# Technique   numpy-array-manipulation
# Time        O(N*M)
# Space       O(N*M)
# Insight     The implementation utilizes NumPy's built-in methods to perform matrix transposition and array flattening on an N by M integer grid.
# Interview   Before: "How would you transform a 2D matrix into its transpose and a 1D array?" After: "I use numpy.transpose and flatten, which operate in O(N*M) time and space, where N and M are the dimensions of the input matrix."
# Pitfalls    (1) Failing to correctly parse the N and M dimensions from the first line of input.  (2) Assuming the input matrix is square when the problem explicitly defines N rows and M columns.  (3) Confusing the order of operations by printing the flattened array before the transposed matrix.
# ──────────────────────────────────────────────────

import numpy

n, m = map(int, input().split())

matrix = numpy.array([list(map(int, input().split())) for _ in range(n)])


print(numpy.transpose(matrix))

print(matrix.flatten())





