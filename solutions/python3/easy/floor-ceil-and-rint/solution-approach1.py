# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/challenges/floor-ceil-and-rint/problem?isFullScreen=true
# Problem     Floor, Ceil and Rint
# Difficulty  Easy
# Subdomain   Numpy
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-21, 08:39 a.m.
# Technique   numpy-element-wise-math
# Time        O(N)
# Space       O(N)
# Insight     The implementation utilizes NumPy's vectorized mathematical functions to apply floor, ceil, and rint operations across the entire input array in a single pass.
# Interview   Before: "I would iterate through the list and apply math functions manually." After: "Using NumPy's vectorized operations is more efficient, achieving O(N) time complexity while handling the legacy print formatting requirement specified in the problem."
# Pitfalls    (1) Failing to include numpy.set_printoptions(legacy='1.13') results in output format mismatches compared to the expected sample output.  (2) Passing the input directly as strings instead of converting to float causes errors during mathematical operations.
# ──────────────────────────────────────────────────

import numpy

numpy.set_printoptions(legacy='1.13')

A = numpy.array(input().split(), float)

print(numpy.floor(A))
print(numpy.ceil(A))
print(numpy.rint(A))


