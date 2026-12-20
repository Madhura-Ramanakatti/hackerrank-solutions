# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/challenges/np-shape-reshape/problem?isFullScreen=true
# Problem     Shape and Reshape
# Difficulty  Easy
# Subdomain   Numpy
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-20, 09:58 a.m.
# Technique   numpy-array-reshape
# Time        O(N)
# Space       O(N)
# Insight     The code converts a space-separated input string into a flat NumPy array and transforms its dimensions into a 3x3 matrix using the reshape method.
# Interview   Before: "How would you convert a flat list of nine integers into a 3x3 matrix?" After: "I would use numpy.reshape(3, 3) on the array, which operates in O(N) time and O(N) space, ensuring the total number of elements matches the target dimensions."
# Pitfalls    (1) The reshape method requires the total number of elements to be exactly equal to the product of the new dimensions.  (2) Input must contain exactly nine integers to satisfy the 3x3 target shape requirement.
# ──────────────────────────────────────────────────

import numpy

a = numpy.array(list(map(int, input().split())))

print(a.reshape(3,3))
