# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/challenges/np-arrays/problem?isFullScreen=true
# Problem     Arrays
# Difficulty  Easy
# Subdomain   Numpy
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-05, 01:20 p.m.
# Technique   numpy-array-slicing
# Time        O(N)
# Space       O(N)
# Insight     The implementation converts the input list into a NumPy array of floats and utilizes Python's slice notation to reverse the order of elements.
# Interview   Before: "How would you reverse a list and convert it to float types using NumPy?" After: "I would use numpy.array with the dtype=float parameter and apply the [::-1] slice operator, which performs the reversal in O(N) time and space complexity."
# Pitfalls    (1) Failing to specify the dtype=float argument results in an array of integers rather than the required float type.  (2) Forgetting to import the numpy module prevents the use of the numpy.array constructor.
# ──────────────────────────────────────────────────



def arrays(arr):
    return numpy.array(arr, dtype=float)[::-1]

