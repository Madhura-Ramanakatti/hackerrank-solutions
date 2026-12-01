# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/challenges/np-zeros-and-ones/problem?isFullScreen=true
# Problem     Zeros and Ones
# Difficulty  Easy
# Subdomain   Numpy
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-01, 09:59 a.m.
# Technique   numpy-array-initialization
# Time        O(N)
# Space       O(N)
# Insight     The code converts space-separated input into a tuple to define the dimensions for numpy array creation functions.
# Interview   Before: "How do I create a multi-dimensional array of zeros or ones?" After: "You can use numpy.zeros and numpy.ones by passing the shape tuple and setting dtype=int, resulting in O(N) time and space complexity where N is the total number of elements."
# Pitfalls    (1) Failing to specify dtype=int results in default float values, which violates the integer type requirement.  (2) Passing the input string directly to numpy functions instead of converting it to a tuple of integers causes a TypeError.
# ──────────────────────────────────────────────────

import numpy as np

shape = tuple(map(int, input().split()))

print(np.zeros(shape, dtype=int))
print(np.ones(shape, dtype=int))


